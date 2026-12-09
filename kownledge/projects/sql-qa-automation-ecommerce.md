# SQL & QA Automation – E-commerce
- Opis: praktyczny projekt z zakresu QA Automation i SQL oparty na przykładowej aplikacji e-commerce; pokazuje pracę z relacyjną bazą danych, zapytaniami SQL, integracją bazy z Pythonem, testami automatycznymi oraz organizacją pracy w Jira
- Technologie: Python, SQL, SQLite, SQLite3, SQLAlchemy ORM, Pytest, FastAPI, Requests, REST API, Git, Jira
- Link do repo: https://github.com/PatrickTheeProgrammeR/E-commerce-SQL-QA_Automation-Project
- Mój wkład: samemu pisałem cały projekt 
- Poziom doświadczenia (produkcyjnie / projektowo / poznawczo): projektowo
- Znane braki: Brak informacji
- Status według README: projekt ukończony

## Cele projektu
- Praktyczne wykorzystanie zapytań SQL na relacyjnej bazie danych
- Analiza danych e-commerce za pomocą SQL
- Praca z SQLite przy użyciu Pythona
- Wykorzystanie SQLAlchemy ORM do komunikacji z bazą
- Tworzenie REST API w FastAPI
- Testy API w Pytest i Requests
- Weryfikowanie danych z API względem danych w bazie
- Organizacja zadań i procesu testowego w Jira
- Praktyczne wykorzystanie Git

## Baza danych
Tabele: users, products, orders, order_items. Relacje odwzorowują podstawowy proces zakupowy w aplikacji e-commerce.

## SQL
Projekt zawiera zapytania wykorzystujące m.in.: SELECT, WHERE, LIKE, IN, BETWEEN, ORDER BY, LIMIT, JOIN, GROUP BY, HAVING, funkcje agregujące, UPDATE, DELETE, podzapytania, indeksy, transakcje. Zapytania służą do analizy danych oraz do weryfikacji poprawności danych zapisanych w bazie. Pliki: sql/analysis.sql, sql/reports.sql.

## Python i baza danych
Dwa sposoby komunikacji z SQLite:
- SQLite3: połączenie z bazą, wykonywanie zapytań, pobieranie wyników, zapytania parametryzowane
- SQLAlchemy ORM: modele tabel jako klasy Pythona, zapytania przez ORM, operacje CRUD, Session, obsługa transakcji

## REST API (FastAPI)
Własne REST API komunikujące się bezpośrednio z bazą SQLite, z endpointami dla użytkowników, produktów, zamówień i pozycji zamówień:
- GET /users/{user_id}, POST /users, PUT /users/{user_id}, DELETE /users/{user_id}
- GET /products/{product_id}, POST /products
- GET /orders/{order_id}, POST /orders, POST /orders/{order_id}/items

## QA Automation
Testy w Pytest + Requests sprawdzają m.in.: statusy odpowiedzi API, poprawność danych zwracanych przez API, poprawność utworzonych i zaktualizowanych rekordów, poprawność danych w bazie, zgodność danych między API a bazą, obsługę nieprawidłowych danych, zachowanie aplikacji w przypadku błędów.
Przepływ testu: API request → REST API → baza danych → SQLAlchemy/SQL → asercja na bazie → Pytest.
Pliki testowe: test_api_invalid_data.py, test_api_orders.py, test_api_products.py, test_orders.py, test_products.py, test_users.py, wspólny conftest.py.

## Jira i Git
Jira posłużyła do organizacji pracy, śledzenia zadań, błędów i dokumentacji. Zgłoszenia: KAN-4 (Story: rozwój projektu), KAN-5 (baza SQLite i dane testowe), KAN-7 (zapytania SQL i raporty), KAN-8 (modele SQLAlchemy dla zamówień), KAN-9 (endpointy i testy produktów), KAN-10 (dokumentacja uruchomienia), KAN-11 (Bug: niepoprawny oczekiwany status HTTP w teście tworzenia produktu, naprawiony), KAN-12 (dokumentacja Jira i Git w README), KAN-13 (endpointy i testy dla zamówień).
Workflow: To Do → In Progress → Done.
Commity zawierają klucz zadania Jira (np. "KAN-13 Add order API endpoints and validation tests"). Git użyty do wersjonowania, commitów per zadanie, pracy na branchach i dokumentowania zmian.