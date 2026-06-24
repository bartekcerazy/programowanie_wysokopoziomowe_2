# Biblioteka — wersja obiektowa

Projekt konsolowej aplikacji do obsługi biblioteki wykonany w Pythonie.
Jest to Część 2 projektu: refaktoryzacja aplikacji z wersji strukturalnej do programowania obiektowego oraz dodanie roli bibliotekarza.

## Najważniejsze elementy OOP

- `Book` — przechowuje tytuł, autora, liczbę wszystkich sztuk i liczbę dostępnych sztuk.
- `User` — klasa bazowa dla użytkowników, przechowuje login, hasło i rolę.
- `Reader` — klasa czytelnika dziedzicząca po `User`; posiada listę wypożyczonych książek i listę próśb o przedłużenie.
- `Librarian` — klasa bibliotekarza dziedzicząca po `User`.
- `ExtensionRequest` — reprezentuje prośbę czytelnika o przedłużenie wypożyczenia.
- `Library` — przechowuje książki, użytkowników i realizuje logikę biznesową programu.

## Zastosowane wymagania techniczne

- Dziedziczenie: `Reader` i `Librarian` dziedziczą po `User`.
- Hermetyzacja: hasło użytkownika jest przechowywane jako `_password`, a liczby sztuk książki jako `_total_copies` i `_available_copies`.
- Properties: dostęp do liczby sztuk książki przez `total_copies`, `available_copies` i `is_available`.
- Metoda specjalna `__str__` w klasach `Book` i `ExtensionRequest`.
- Dane początkowe są tworzone jako instancje klas.
- Menu zależne od roli użytkownika.

## Funkcje programu

### Czytelnik

- Logowanie
- Przeglądanie katalogu książek
- Wypożyczanie książek
- Wyświetlanie własnych wypożyczeń
- Wysyłanie próśb o przedłużenie wypożyczenia
- Wyświetlanie statusów własnych próśb

### Bibliotekarz

- Logowanie
- Przeglądanie katalogu książek
- Wyświetlanie wszystkich aktualnych wypożyczeń wraz z loginami czytelników
- Obsługa próśb o przedłużenie: akceptacja albo odrzucenie

## Dane testowe

### Czytelnicy

| Login | Hasło | Rola |
|---|---|---|
| ania | 1234 | czytelnik |
| bartek | abcd | czytelnik |
| celina | haslo | czytelnik |

### Bibliotekarz

| Login | Hasło | Rola |
|---|---|---|
| admin | admin | bibliotekarz |

## Uruchomienie

```bash
python main.py
```

## Przykładowy scenariusz testowy

1. Zaloguj się jako czytelnik, np. `ania` / `1234`.
2. Wypożycz książkę, np. `Lalka`.
3. Wejdź w `Moje wypożyczenia` i sprawdź, czy książka jest widoczna.
4. Wyślij prośbę o przedłużenie wypożyczenia.
5. Wyloguj się.
6. Zaloguj się jako bibliotekarz: `admin` / `admin`.
7. Wejdź w `Lista wszystkich wypożyczeń`.
8. Wejdź w `Obsłuż prośby o przedłużenie` i zaakceptuj albo odrzuć prośbę.
