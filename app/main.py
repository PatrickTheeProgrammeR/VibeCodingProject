import json
import logging
import time
import uuid
from typing import Literal

from fastapi import FastAPI, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel, ValidationError, field_validator
from starlette.exceptions import HTTPException as StarletteHTTPException

from .agent_core import AppError, answer, stream_answer, validate_messages
from .auth import key_id, rate_limit_ok
from .config import get_settings

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("agent")

# /docs i domyślny /openapi.json wyłączone; własny /openapi.json jest za auth
app = FastAPI(title="Agent rekrutacyjny — Patryk Janaś", docs_url=None, redoc_url=None, openapi_url=None)

SEC_HEADERS = {
    "Content-Security-Policy": "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; "
                               "connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
    "X-Frame-Options": "DENY",
}


def err(status: int, code: str, message: str, headers: dict | None = None) -> JSONResponse:
    return JSONResponse({"error": {"code": code, "message": message}}, status_code=status, headers=headers)


class _TooLarge(Exception):
    pass


class BodyLimit:
    """Czysty ASGI: odrzuca zbyt duże body zanim zostanie sparsowane."""
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        limit = get_settings().max_body_bytes
        cl = dict(scope["headers"]).get(b"content-length")
        if cl and cl.isdigit() and int(cl) > limit:
            return await self._reject(send)
        total, started = 0, False

        async def limited_receive():
            nonlocal total
            msg = await receive()
            if msg["type"] == "http.request":
                total += len(msg.get("body", b""))
                if total > limit:
                    raise _TooLarge
            return msg

        async def tracking_send(msg):
            nonlocal started
            started = started or msg["type"] == "http.response.start"
            await send(msg)

        try:
            await self.app(scope, limited_receive, tracking_send)
        except _TooLarge:
            if not started:
                await self._reject(send)

    @staticmethod
    async def _reject(send):
        body = json.dumps({"error": {"code": "payload_too_large", "message": "Zbyt duże żądanie."}}).encode()
        await send({"type": "http.response.start", "status": 413,
                    "headers": [(b"content-type", b"application/json"), (b"content-length", str(len(body)).encode())]})
        await send({"type": "http.response.body", "body": body})


@app.middleware("http")
async def meta_middleware(request: Request, call_next):
    rid = uuid.uuid4().hex[:12]
    request.state.rid = rid
    t0 = time.monotonic()
    resp = await call_next(request)
    for k, v in SEC_HEADERS.items():
        resp.headers[k] = v
    resp.headers["X-Request-Id"] = rid
    # Logi: wyłącznie metadane (bez treści rozmów, bez kluczy, bez query stringu)
    log.info(json.dumps({"rid": rid, "method": request.method, "path": request.url.path,
                         "status": resp.status_code, "ms": int((time.monotonic() - t0) * 1000)}))
    return resp


app.add_middleware(BodyLimit)  # dodane jako ostatnie => najbardziej zewnętrzne


@app.exception_handler(AppError)
async def _app_error(_, e: AppError):
    return err(e.status, e.code, e.message)


@app.exception_handler(RequestValidationError)
async def _validation(_, e):
    return err(400, "invalid_request", "Nieprawidłowe żądanie.")


@app.exception_handler(StarletteHTTPException)
async def _http(_, e: StarletteHTTPException):
    return err(e.status_code, "not_found" if e.status_code == 404 else "invalid_request", "Błąd żądania.")


@app.exception_handler(Exception)
async def _unhandled(_, e: Exception):
    return err(500, "internal_error", "Błąd wewnętrzny.")  # bez stack trace


def client_ip(request: Request) -> str:
    xff = request.headers.get("x-forwarded-for", "")
    return xff.split(",")[0].strip() or (request.client.host if request.client else "unknown")


def guard(request: Request) -> None:
    """IP-limit -> auth -> limit klucza -> wyłącznik. Wołane PRZED parsowaniem body."""
    ok, wait = rate_limit_ok("ip:" + client_ip(request))
    if not ok:
        raise _limited(wait)
    kid = key_id(request.headers.get("authorization"))
    if kid is None:
        raise AppError(401, "unauthorized", "Brak dostępu.")  # jednolity komunikat
    ok, wait = rate_limit_ok("key:" + kid)
    if not ok:
        raise _limited(wait)
    if not get_settings().service_enabled:
        raise AppError(503, "service_disabled", "Usługa jest wyłączona.")


class _limited(Exception):
    def __init__(self, wait: int):
        self.wait = wait


@app.exception_handler(_limited)
async def _rate(_, e: _limited):
    return err(429, "rate_limited", "Zbyt wiele żądań.", {"Retry-After": str(e.wait)})


class Msg(BaseModel):
    role: Literal["user", "assistant"]
    content: str

    @field_validator("content")
    @classmethod
    def not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("empty")
        return v


class ChatRequest(BaseModel):
    messages: list[Msg]
    stream: bool = False


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/openapi.json")
def openapi(request: Request):
    guard(request)
    return JSONResponse(app.openapi())


@app.post("/api/chat")
async def chat(request: Request):
    guard(request)
    try:
        req = ChatRequest.model_validate_json(await request.body())
    except ValidationError:
        raise AppError(400, "invalid_request", "Nieprawidłowe żądanie.")
    msgs = [m.model_dump() for m in req.messages]
    validate_messages(msgs)

    if not req.stream:
        text = await run_in_threadpool(answer, msgs)
        return {"answer": text, "request_id": request.state.rid}

    def sse():
        try:
            for piece in stream_answer(msgs):
                yield f"data: {json.dumps({'type': 'delta', 'text': piece}, ensure_ascii=False)}\n\n"
            yield 'data: {"type":"done"}\n\n'
        except AppError as e:
            yield f"data: {json.dumps({'type': 'error', 'code': e.code, 'message': e.message}, ensure_ascii=False)}\n\n"

    return StreamingResponse(sse(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no"})
