# Ograniczenia kandydata (Patryk Janaś)

## Doświadczenie komercyjne
- Brak doświadczenia komercyjnego: żadnej pracy, stażu ani zleceń w IT.
- Całe doświadczenie pochodzi z własnych projektów, nauki i kursów.
- Żadnej z technologii z CV kandydat nie używał w prawdziwej pracy, tylko w projektach. Niektóre projekty można określić jako produkcyjne (kandydat wskazał przykład Clean Code Analyzera).

## Poziom znajomości technologii
- React: kandydat go nie zna.
- Docker: podstawy.
- SQL: podstawy z rozszerzeniem ("podstawy+").
- JavaScript: podstawy.

## Rola AI w projektach
- Większość projektów kandydat napisał samodzielnie, linijka po linijce.
- AI dawało szkic projektu i strukturę plików.
- Clean Code Analyzer: cały frontend (React) napisało AI. W backendzie kandydat tylko lekko korzystał z pomocy AI.

## Praca zespołowa
- Kandydat pracował wyłącznie samodzielnie, bez zespołu.
- Brak doświadczenia w code review ani w PR-ach z innymi osobami jedynie samodzielnie i z agentami AI.

## Rodzaje testów

### Co kandydat robił (w projektach własnych, nie komercyjnie)
- Testy UI / end-to-end (Playwright): logowanie, inventory, koszyk, pełny scenariusz checkout na SauceDemo (playwright-mini-project, playwright-hybrid-framework)
- Testy API (Playwright APIRequestContext oraz Pytest + Requests): CRUD, statusy HTTP, poprawność zwracanych danych (playwright-hybrid-framework, sql-qa-automation-ecommerce)
- Testy autoryzacji API w sensie funkcjonalnym: sprawdzanie działania logowania i tokenu w restful-booker. To nie są testy bezpieczeństwa
- Testy hybrydowe: setup danych przez API, weryfikacja przez UI
- Testy z mockowaniem i blokowaniem żądań sieciowych (page.route, route.abort, route.fulfill)
- Testy negatywne i walidacji danych: obsługa nieprawidłowych danych i błędów (sql-qa-automation-ecommerce, test_api_invalid_data)
- Testy zgodności danych API z bazą danych (SQL / SQLAlchemy)
- Testy logiki biznesowej na poziomie kodu w Pytest: Cart, User, Order, Discount, w tym przypadki brzegowe i wyjątki (shop-logic-PyTest)
- Testy data-driven / parametryzowane (parametrize, JSON, Faker)
- Testy regresyjne i smoke jako uruchamianie zestawów po markerach, w CI na GitHub Actions

### Czego kandydat nie robił
- Testy bezpieczeństwa, dostępności i kontraktowe

### Czego kandydat nie wie
- Testy wydajnościowe i mobilne: brak informacji, czy kiedykolwiek je robił

## Język angielski
- Poziom B1, możliwe że B2. Kandydat sam mówi, że nie jest mocny z angielskiego.

## Czego unika
- Delegacje.

## Dostępność
- Może zacząć od zaraz i jest otwarty na wszystko.

## Czego nie wiadomo
- Tryb pracy (zdalnie, hybrydowo, stacjonarnie) i gotowość do przeprowadzki: brak danych.
- Przejście z QA na rolę Forward Deployed Engineer: brak komentarza kandydata.