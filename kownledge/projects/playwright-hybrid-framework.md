# Playwright Hybrid Test Automation Framework
- Opis: hybrydowy framework do automatyzacji testów łączący testy UI (Playwright) i testy API (Playwright APIRequestContext) w jednym projekcie opartym o Pytest, z pipeline'em CI/CD na GitHub Actions. Według README powstał jako portfolio pod rekrutację na stanowisko Automation Testera
- Technologie: Python 3.12, Playwright (Sync API), Pytest, Faker, Allure (allure-pytest), GitHub Actions
- Link do repo: https://github.com/PatrickTheeProgrammeR/Playwright_Hybrid_Framework
- Mój wkład: Projekt wykonany samodzielnie, szkic i struktura plików z pomocą AI 
- Poziom doświadczenia (produkcyjnie / projektowo / poznawczo): projektowo
- Znane braki: już opisane w README (bez Dockerfile, brak publikacji raportu na GitHub Pages, brak matrixa przeglądarek). Do tego testy tylko na publicznych aplikacjach demo (SauceDemo, restful-booker), co wynika z README

## Środowiska testowe
- UI: saucedemo.com (aplikacja e-commerce demo)
- API: restful-booker (publiczne REST API do nauki testów API, CRUD + autoryzacja)

## Architektura projektu
- config/: config.py (base URL-e, timeout, tryb headless), .env.example
- src/pages/: Page Object Model (base_page, login_page, inventory_page, cart_page, checkout_page)
- src/api/: api_client.py (klient API, CRUD + auth na restful-booker), endpoints.py (stałe ze ścieżkami)
- src/utils/data_factory.py: generowanie danych testowych (Faker)
- tests/ui/: test_login, test_login_parametrize (data-driven), test_cart, test_checkout (pełny scenariusz e2e), test_network_mock (mockowanie żądań sieciowych przez page.route)
- tests/api/: test_booking_crud (pełny CRUD + auth), test_auth
- tests/e2e/: test_api_setup_ui_verify (wzorzec hybrydowy: API setup, UI weryfikacja)
- tests/conftest.py: fixtures playwright_instance, page, api_context, logged_in_page
- .github/workflows/ci.yml: pipeline CI

## Zastosowane wzorce
- Page Object Model: rozdzielenie locatorów i akcji od logiki testów
- Asercje wyłącznie w testach: Page Objecty i klient API zwracają dane, testy decydują co sprawdzić
- Współdzielona instancja Playwrighta (conftest.py, fixture playwright_instance, scope session): unikanie kolizji dwóch instancji Sync API
- storage_state (fixture logged_in_page): zapis i odtwarzanie sesji, pomijanie logowania w testach
- Mockowanie sieci (page.route): testowanie UI w izolacji od realnych zasobów
- Hybryda API + UI: setup danych przez API, weryfikacja przez UI w jednym teście
- Auth przez Cookie (api_client.py): obsługa niestandardowej autoryzacji restful-booker (token w nagłówku Cookie)
- Data-driven testing: @pytest.mark.parametrize + dane z Fakera
- Markery smoke / regression: selektywne uruchamianie testów
- CI/CD: cache zależności i przeglądarek, wyniki Allure, upload artefaktów

## CI/CD
Każdy push uruchamia pipeline na GitHub Actions, który:
1. Instaluje Pythona i zależności (z cache pip)
2. Instaluje przeglądarkę Chromium (z cache)
3. Uruchamia pełny zestaw testów i generuje surowe wyniki Allure
4. Generuje raport HTML (allure generate) i wgrywa go jako artefakt allure-report, do pobrania z zakładki Actions, nawet przy nieudanym przebiegu testów
Raport Allure zawiera wyniki testów, wykonane kroki, załączniki i szczegóły wykonania.

## Świadome decyzje i ograniczenia (z README)
- Bez Dockerfile: CI/CD na GitHub Actions pełni analogiczną rolę demonstracji odtwarzalności środowiska; osobny kontener uznano za nadmiarowy
- restful-booker resetuje dane co 10 minut: testy API same tworzą i porządkują dane w ramach jednego przebiegu, nie zakładają trwałości między uruchomieniami
- Publikacja raportu Allure na GitHub Pages i matrix przeglądarek: świadomie odłożone na później, poza zakresem tej wersji