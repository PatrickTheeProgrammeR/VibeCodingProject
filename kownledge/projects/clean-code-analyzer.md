# Clean Code Analyzer
- Opis: fullstack aplikacja do analizy czystości kodu (FastAPI + React) z autoryzacją użytkownika, REST API i wdrożeniem na Vercel + Render
- Technologie: Python 3.12, FastAPI, OpenAI SDK (AsyncOpenAI), HTTPX, Pydantic, Uvicorn, React 19, Vite 6, Monaco Editor, Supabase, Docker
- Link do repo (backend): github.com/PatrickTheeProgrammeR/clean-code-analyzer-backend
- Link do repo (frontend): github.com/PatrickTheeProgrammeR/clean-code-analyzer-frontend
- Link do działającej aplikacji LIVE na serwerze Vercel: https://clean-code-analyzer-frontend.vercel.app
- Mój wkład: samemu z pomocą AI przede wszystkim szkic i zamysł projektu jak i frontend, backend nadzorowałem sam i pisałem w więszkości
- Poziom doświadczenia (produkcyjnie / projektowo / poznawczo): projektowo-produkcyjne
- Znane braki: Brak informacji

## Opis działania
Narzędzie wspomagające pisanie czystego kodu: użytkownik wkleja fragment kodu, wybiera standard analizy i dostaje szczegółowy feedback oparty na modelach OpenAI. Może też wkleić własną poprawkę i sprawdzić, czy rozwiązała wykryte problemy. Frontend i backend to dwa osobne repozytoria, działające niezależnie i komunikujące się przez REST API.

## Kluczowe funkcje
- Analiza kodu: wykrywanie naruszeń clean code z opisem i sugestiami
- Review poprawki: ocena poprawki wklejonej przez użytkownika
- Import z GitHuba: backend pobiera plik z publicznego repo po podanym URL
- Autoryzacja: rejestracja i logowanie przez Supabase (JWT)
- Monaco Editor: edytor kodu z podświetlaniem składni
- Klucz OpenAI podawany przez użytkownika w UI; backend go nie przechowuje ani nie loguje
- Swagger UI z dokumentacją API pod /docs

## Architektura i flow
1. Użytkownik loguje się przez Supabase (JWT)
2. Frontend (Vercel) wysyła kod i klucz OpenAI do backendu przez REST API
3. Backend (Render) waliduje request, odpytuje OpenAI, zwraca analizę
4. Użytkownik widzi feedback i może wkleić poprawkę do review

## Endpointy backendu
- GET /api/health: healthcheck
- POST /api/analyze-code: analiza kodu
- POST /api/review-user-fix: ocena poprawki użytkownika
- POST /api/fetch-github: pobranie pliku z publicznego repo GitHuba

## Wdrożenie
- Frontend: Vercel (auto-deploy z GitHuba po pushu na main)
- Backend: Render (Web Service, darmowy plan; pierwsze żądanie po dłuższej nieaktywności może trwać do minuty, tzw. cold start)
- Supabase: autoryzacja i baza użytkowników
- Docker: lokalne uruchomienie, osobno backend i frontend
- Zmienne środowiskowe backendu: CORS_RESTRICT, CORS_ALLOW_ORIGINS
- Zmienne środowiskowe frontendu: VITE_API_URL, VITE_SUPABASE_URL, VITE_SUPABASE_ANON_KEY

## Demo
- Frontend: clean-code-analyzer-frontend.vercel.app
- Backend API: clean-code-analyzer-backend.onrender.com
- Swagger UI: clean-code-analyzer-backend.onrender.com/docs