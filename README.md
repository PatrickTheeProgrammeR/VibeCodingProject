# Agent rekrutacyjny — Patryk Janaś

Live Demo: https://vibecodingproject1-1t2p40q91-patricktheeprogrammers-projects.vercel.app

Agent AI odpowiadający na pytania o CV, projekty i ograniczenia kandydata (rekrutacja MKM Labs, FDE).

- **Czat:** strona główna (wymaga klucza dostępu)
- **REST:** `POST /api/chat`, nagłówek `Authorization: Bearer <KLUCZ>`
- Body: `{"messages":[{"role":"user","content":"..."}],"stream":false}` (role: `user`/`assistant`, ostatnia = `user`)
- `stream:false` → `{"answer","request_id"}`; `stream:true` → SSE (`delta` / `done` / `error`)
- Błędy: `{"error":{"code","message"}}` — 400 `invalid_request`, 401 `unauthorized`, 413 `payload_too_large`, 429 `rate_limited` (+`Retry-After`), 503 `service_disabled`
- `GET /api/health` — bez autoryzacji

```bash
curl -sS $URL/api/chat -H "Authorization: Bearer $AGENT_KEY" -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Jakie ma ograniczenia?"}],"stream":false}'
```

## Architektura
FastAPI na Vercel · jedna funkcja `answer()` · model OpenAI · wiedza z `knowledge/*.md` w prompcie (bez RAG) ·
bezstanowo, bez narzędzi · klucz Bearer (w env tylko hash SHA-256, wygasa 2026-12-20) · limity rozmiaru, rate limit,
filtr wyjścia, nagłówki bezpieczeństwa · limit kosztów: osobny klucz OpenAI z kredytem prepaid.

## Lokalnie
```bash
pip install -r requirements.txt
cp .env.example .env   # uzupełnij OPENAI_API_KEY i ACCESS_KEY_SHA256
uvicorn app.main:app --reload
pytest                 # testy offline; LIVE_URL + LIVE_KEY włączają testy na prawdziwym modelu
```
Hash klucza: `python -c "import hashlib,sys;print(hashlib.sha256(sys.argv[1].encode()).hexdigest())" KLUCZ`