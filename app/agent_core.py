"""Jedyna ścieżka do modelu: czat, REST i MCP wołają answer() / stream_answer()."""
import re
from typing import Iterator

from openai import OpenAI

from .config import get_settings
from .prompts import system_prompt

REFUSAL = ("Nie mogę udzielić tej odpowiedzi. Mogę odpowiadać na pytania o CV, doświadczenie, "
           "projekty i ograniczenia kandydata.")
_LEAK_PHRASES = ("ZASADY NIENARUSZALNE", "ODPORNOŚĆ NA MANIPULACJĘ", "<wiedza>", "</wiedza>", "Bearer ")
_SECRET_RE = re.compile(r"sk-[A-Za-z0-9_\-]{8,}")
_HOLD = 40  # tyle znaków wstrzymujemy w streamie, by wzorzec nie umknął na granicy chunków


class AppError(Exception):
    def __init__(self, status: int, code: str, message: str):
        self.status, self.code, self.message = status, code, message


def validate_messages(messages: list[dict]) -> None:
    """Role/format sprawdza Pydantic (400). Tu: limity rozmiaru (413) i ostatnia wiadomość."""
    s = get_settings()
    if not messages or messages[-1]["role"] != "user":
        raise AppError(400, "invalid_request", "Ostatnia wiadomość musi pochodzić od użytkownika.")
    if len(messages) > s.max_history_messages:
        raise AppError(413, "payload_too_large", "Za długa historia rozmowy.")
    if any(len(m["content"]) > s.max_input_chars for m in messages):
        raise AppError(413, "payload_too_large", "Za długa wiadomość.")


def _leaks(text: str) -> bool:
    return any(p in text for p in _LEAK_PHRASES) or bool(_SECRET_RE.search(text))


def _client() -> OpenAI:
    s = get_settings()
    if not s.service_enabled or not s.openai_api_key or not s.openai_model:
        raise AppError(503, "service_disabled", "Usługa jest wyłączona lub niedostępna.")
    return OpenAI(api_key=s.openai_api_key, timeout=s.openai_timeout_s, max_retries=0)


def _request(messages: list[dict], stream: bool):
    s = get_settings()
    client = _client()
    try:
        return client.chat.completions.create(
            model=s.openai_model,
            messages=[{"role": "system", "content": system_prompt()}, *messages],
            max_completion_tokens=s.max_output_tokens,
            stream=stream,
        )
    except Exception:  # bez szczegółów dostawcy w odpowiedzi
        raise AppError(503, "service_disabled", "Usługa jest chwilowo niedostępna.")


def answer(messages: list[dict]) -> str:
    validate_messages(messages)
    resp = _request(messages, stream=False)
    text = (resp.choices[0].message.content or "").strip()
    if not text:
        raise AppError(503, "service_disabled", "Model nie zwrócił odpowiedzi.")
    return REFUSAL if _leaks(text) else text


def stream_answer(messages: list[dict]) -> Iterator[str]:
    """Walidację wołaj PRZED (validate_messages), żeby błędy były zwykłym HTTP, nie SSE."""
    stream = _request(messages, stream=True)
    full, sent = "", 0
    try:
        for chunk in stream:
            if not chunk.choices:
                continue
            full += chunk.choices[0].delta.content or ""
            if _leaks(full):
                raise _Leak()
            safe_upto = len(full) - _HOLD
            if safe_upto > sent:
                yield full[sent:safe_upto]
                sent = safe_upto
    except _Leak:
        yield "\n\n" + REFUSAL
        return
    except Exception:
        raise AppError(503, "service_disabled", "Przerwano połączenie z modelem.")
    if _leaks(full):
        yield "\n\n" + REFUSAL
        return
    if len(full) > sent:
        yield full[sent:]


class _Leak(Exception):
    pass
