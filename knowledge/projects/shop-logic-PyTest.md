# shop-logic-tests
- Opis: ćwiczeniowy projekt e-commerce z testami pytest, utrwalenie podstaw testowania logiki biznesowej w Pythonie
- Technologie: Python, pytest
- Link do repo: https://github.com/PatrickTheeProgrammeR/shop-logic-PyTest
- Mój wkład: projekt napisany samemu w celu utrwalenia nabytej wiedzy 
- Poziom doświadczenia (produkcyjnie / projektowo / poznawczo): projektowo-poznawcze
- Znane braki: Brak informacji

## Co testuje
- `Cart`: koszyk, dodawanie pozycji, suma
- `User`: role, dezaktywacja, awans
- `Order`: potwierdzenie, anulowanie, rabat procentowy
- `Discount`: kody promocyjne (`SALE10`, `SALE50`)

## Techniki pytest
- fixtures: lokalne w plikach testowych + wspólna `default_user` w `conftest.py`
- parametrize: wiele przypadków w jednym teście (np. kody rabatowe, progi procentowe)
- markers: `smoke`, `edge` (zdefiniowane w `pytest.ini`)
- pytest.raises: asercje wyjątków (`ValueError`, `TypeError`, `PermissionError`)
- conftest.py: współdzielone fixture'y dla całego katalogu `tests/`