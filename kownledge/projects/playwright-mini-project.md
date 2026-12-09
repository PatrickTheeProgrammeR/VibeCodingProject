# playwright-mini-project
- Opis: projekt testów E2E dla aplikacji SauceDemo, napisany w Playwright + pytest (Python)
- Technologie: Python, Playwright, pytest, GitHub Actions
- Link do repo: https://github.com/PatrickTheeProgrammeR/playwright-mini-project
- Mój wkład: projekt napisany samemu w celu utrwalenia nabytej wiedzy 
- Poziom doświadczenia (produkcyjnie / projektowo / poznawczo): projektowo
- Znane braki: Brak informacji

## Co testuje
- Logowanie: 4 scenariusze (valid, locked, invalid, puste pola), data-driven z JSON
- Inventory: liczba produktów, koszyk, sortowanie alfabetyczne i cenowe
- Network: blokowanie zasobów (`route.abort`), mockowanie odpowiedzi (`route.fulfill`)
- API + UI: setup przez HTTP request, weryfikacja przez UI

## CI
Testy uruchamiane automatycznie na każdy push (GitHub Actions), wyniki w zakładce Actions.

