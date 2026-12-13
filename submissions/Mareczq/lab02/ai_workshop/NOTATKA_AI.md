# Notatka: jak użyłem AI (warsztat ai_workshop)

Całość warsztatu wykonał na moje zlecenie asystent AI Claude. Microsoft 365 Copilot Chat nie był użyty.

1. **bad_example.py** – błąd: dzielenie przez `len(record)` (liczba kluczy ostatniego słownika) zamiast `len(records)`. Test `test_average_age_basic_case` przechodził przypadkiem, bo dwa rekordy mają po dwa klucze (`name`, `age`) – zielony test nie dowodzi poprawności. Dodałem test z trzema rekordami oraz jawny `ValueError` dla pustej listy.
2. **risk_score.py** – po ręcznym przeliczeniu `52*0.2 + 240*0.05 - 150*0.03 = 17.9`. Błędny był więc **test** (oczekiwał 18.9), a nie funkcja. Poprawiłem test. Własny przypadek brzegowy: wartości równe 0 – komunikat mówi „positive”, a oryginał przepuszczał `age == 0` i `cholesterol == 0`, więc poprawiłem warunki na `<= 0` i dopisałem testy.
3. **analyze_heart_data.py** – poprawiona ścieżka do danych (`../../../../data/churn.csv`), rozszerzony raport: braki per kolumna (60 braków, wszystkie w `monthly_charges`), odsetek churnu ogółem i wg `contract` / `internet`, statystyki kolumn liczbowych. Własne ulepszenie: odsetek churnu w podziale na typ umowy (monthly 53,6%, yearly 29,3%, two_year 17,8%).
4. **Refaktoryzacja** – `analyze_heart_data.py`: raport rozbity na małe funkcje (`missing_by_column`, `churn_rate_by`, `numeric_summary`, `extended_report`), ścieżka w stałej, docstringi. Lepiej, bo każda część jest osobno testowalna i `basic_report` działa jak wcześniej.
