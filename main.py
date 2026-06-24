# Praca projektowa
# Część 2 — Programowanie obiektowe
# Temat: Biblioteka — refaktoryzacja do OOP i rola bibliotekarza


class Book:
    """Reprezentuje książkę w bibliotece."""

    def __init__(self, title, author, total_copies):
        self.title = title
        self.author = author
        self._total_copies = total_copies
        self._available_copies = total_copies

    @property
    def total_copies(self):
        return self._total_copies

    @property
    def available_copies(self):
        return self._available_copies

    @property
    def is_available(self):
        return self._available_copies > 0

    def borrow(self):
        """Zmniejsza liczbę dostępnych sztuk, jeśli książka jest dostępna."""
        if not self.is_available:
            return False

        self._available_copies -= 1
        return True

    def return_copy(self):
        """Zwiększa liczbę dostępnych sztuk, jeśli nie przekracza liczby wszystkich sztuk."""
        if self._available_copies < self._total_copies:
            self._available_copies += 1
            return True

        return False

    def __str__(self):
        return (
            f"{self.title} — {self.author} "
            f"(dostępne: {self.available_copies}/{self.total_copies})"
        )


class User:
    """Klasa bazowa dla wszystkich użytkowników systemu."""

    def __init__(self, login, password, role):
        self.login = login
        self._password = password
        self.role = role

    def authenticate(self, password):
        return self._password == password

    def show_menu(self):
        raise NotImplementedError("Klasy pochodne muszą zaimplementować show_menu().")


class Reader(User):
    """Czytelnik biblioteki."""

    def __init__(self, login, password):
        super().__init__(login, password, "czytelnik")
        self.borrowed_books = []
        self.extension_requests = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def add_extension_request(self, request):
        self.extension_requests.append(request)

    def show_menu(self):
        print("\n=== Menu czytelnika ===")
        print("1. Przeglądaj katalog książek")
        print("2. Wypożycz książkę")
        print("3. Moje wypożyczenia")
        print("4. Wyślij prośbę o przedłużenie")
        print("5. Moje prośby o przedłużenie")
        print("6. Wyloguj")


class Librarian(User):
    """Bibliotekarz obsługujący bibliotekę."""

    def __init__(self, login, password):
        super().__init__(login, password, "bibliotekarz")

    def show_menu(self):
        print("\n=== Menu bibliotekarza ===")
        print("1. Przeglądaj katalog książek")
        print("2. Lista wszystkich wypożyczeń")
        print("3. Obsłuż prośby o przedłużenie")
        print("4. Wyloguj")


class ExtensionRequest:
    """Prośba czytelnika o przedłużenie wypożyczenia książki."""

    def __init__(self, reader, book):
        self.reader = reader
        self.book = book
        self.status = "oczekuje"

    def accept(self):
        self.status = "zaakceptowana"

    def reject(self):
        self.status = "odrzucona"

    def __str__(self):
        return (
            f"{self.reader.login} prosi o przedłużenie książki "
            f"'{self.book.title}' — status: {self.status}"
        )


class Library:
    """Przechowuje książki, użytkowników i realizuje logikę biznesową biblioteki."""

    def __init__(self):
        self.books = []
        self.users = []
        self.extension_requests = []

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        self.users.append(user)

    def authenticate_user(self, login, password):
        for user in self.users:
            if user.login == login and user.authenticate(password):
                return user
        return None

    def find_book_by_title(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, reader, title):
        book = self.find_book_by_title(title)

        if book is None:
            return False, "Nie znaleziono książki o podanym tytule."

        if not isinstance(reader, Reader):
            return False, "Tylko czytelnik może wypożyczać książki."

        if book.borrow():
            reader.borrow_book(book)
            return True, f"Książka została wypożyczona: {book.title}"

        return False, "Brak dostępnych sztuk tej książki."

    def get_all_loans(self):
        loans = []

        for user in self.users:
            if isinstance(user, Reader):
                for book in user.borrowed_books:
                    loans.append((user, book))

        return loans

    def create_extension_request(self, reader, book_index):
        if not isinstance(reader, Reader):
            return False, "Tylko czytelnik może wysłać prośbę o przedłużenie."

        if not reader.borrowed_books:
            return False, "Nie masz aktualnie żadnych wypożyczonych książek."

        if book_index < 0 or book_index >= len(reader.borrowed_books):
            return False, "Niepoprawny numer książki."

        book = reader.borrowed_books[book_index]

        for request in self.extension_requests:
            if (
                request.reader == reader
                and request.book == book
                and request.status == "oczekuje"
            ):
                return False, "Taka prośba już oczekuje na obsługę."

        request = ExtensionRequest(reader, book)
        reader.add_extension_request(request)
        self.extension_requests.append(request)
        return True, "Prośba o przedłużenie została wysłana."

    def get_pending_extension_requests(self):
        return [request for request in self.extension_requests if request.status == "oczekuje"]

    def process_extension_request(self, request_index, decision):
        pending_requests = self.get_pending_extension_requests()

        if request_index < 0 or request_index >= len(pending_requests):
            return False, "Niepoprawny numer prośby."

        request = pending_requests[request_index]

        if decision == "a":
            request.accept()
            return True, "Prośba została zaakceptowana."

        if decision == "o":
            request.reject()
            return True, "Prośba została odrzucona."

        return False, "Niepoprawna decyzja. Wpisz 'a' albo 'o'."

    def show_catalog(self):
        print("\n=== Katalog książek ===")

        if not self.books:
            print("Brak książek w bibliotece.")
            return

        for number, book in enumerate(self.books, start=1):
            print(f"{number}. {book}")

    def show_all_loans(self):
        print("\n=== Wszystkie wypożyczenia ===")
        loans = self.get_all_loans()

        if not loans:
            print("Aktualnie nie ma żadnych wypożyczeń.")
            return

        for number, (reader, book) in enumerate(loans, start=1):
            print(f"{number}. {book.title} — wypożyczył użytkownik: {reader.login}")


# Dane początkowe tworzone jako instancje klas
library = Library()

library.add_book(Book("Lalka", "Bolesław Prus", 3))
library.add_book(Book("Pan Tadeusz", "Adam Mickiewicz", 2))
library.add_book(Book("Quo Vadis", "Henryk Sienkiewicz", 4))
library.add_book(Book("Ferdydurke", "Witold Gombrowicz", 1))
library.add_book(Book("Zbrodnia i kara", "Fiodor Dostojewski", 2))

library.add_user(Reader("ania", "1234"))
library.add_user(Reader("bartek", "abcd"))
library.add_user(Reader("celina", "haslo"))
library.add_user(Librarian("admin", "admin"))


def login_user():
    """Obsługuje logowanie użytkownika. Użytkownik ma maksymalnie 3 próby."""
    attempts = 3

    while attempts > 0:
        print("\n=== Logowanie ===")
        login = input("Podaj login: ")
        password = input("Podaj hasło: ")

        user = library.authenticate_user(login, password)

        if user is not None:
            print("\nZalogowano pomyślnie!")
            print(f"Witaj, {user.login}. Twoja rola: {user.role}")
            return user

        attempts -= 1
        print("Niepoprawny login lub hasło.")
        print("Pozostało prób:", attempts)

    print("\nPrzekroczono liczbę prób logowania. Program zostaje zakończony.")
    return None


def show_reader_loans(reader):
    print("\n=== Moje wypożyczenia ===")

    if not reader.borrowed_books:
        print("Nie masz aktualnie żadnych wypożyczonych książek.")
        return

    for number, book in enumerate(reader.borrowed_books, start=1):
        print(f"{number}. {book.title} — {book.author}")


def borrow_book_view(reader):
    print("\n=== Wypożyczenie książki ===")
    title = input("Podaj tytuł książki: ")
    success, message = library.borrow_book(reader, title)
    print(message)


def create_extension_request_view(reader):
    print("\n=== Prośba o przedłużenie ===")

    if not reader.borrowed_books:
        print("Nie masz aktualnie żadnych wypożyczonych książek.")
        return

    show_reader_loans(reader)

    try:
        number = int(input("Podaj numer książki do przedłużenia: "))
    except ValueError:
        print("Niepoprawny numer książki.")
        return

    success, message = library.create_extension_request(reader, number - 1)
    print(message)


def show_reader_extension_requests(reader):
    print("\n=== Moje prośby o przedłużenie ===")

    if not reader.extension_requests:
        print("Nie wysłano jeszcze żadnych próśb.")
        return

    for number, request in enumerate(reader.extension_requests, start=1):
        print(f"{number}. {request}")


def process_extension_requests_view():
    print("\n=== Obsługa próśb o przedłużenie ===")
    pending_requests = library.get_pending_extension_requests()

    if not pending_requests:
        print("Brak próśb oczekujących na obsługę.")
        return

    for number, request in enumerate(pending_requests, start=1):
        print(f"{number}. {request}")

    try:
        number = int(input("Podaj numer prośby do obsłużenia: "))
    except ValueError:
        print("Niepoprawny numer prośby.")
        return

    decision = input("Zaakceptować czy odrzucić? Wpisz 'a' albo 'o': ").lower()
    success, message = library.process_extension_request(number - 1, decision)
    print(message)


def reader_menu(reader):
    while True:
        reader.show_menu()
        choice = input("Wybierz opcję: ")

        if choice == "1":
            library.show_catalog()
        elif choice == "2":
            borrow_book_view(reader)
        elif choice == "3":
            show_reader_loans(reader)
        elif choice == "4":
            create_extension_request_view(reader)
        elif choice == "5":
            show_reader_extension_requests(reader)
        elif choice == "6":
            print(f"\nWylogowano użytkownika: {reader.login}")
            break
        else:
            print("Niepoprawna opcja. Spróbuj ponownie.")


def librarian_menu(librarian):
    while True:
        librarian.show_menu()
        choice = input("Wybierz opcję: ")

        if choice == "1":
            library.show_catalog()
        elif choice == "2":
            library.show_all_loans()
        elif choice == "3":
            process_extension_requests_view()
        elif choice == "4":
            print(f"\nWylogowano użytkownika: {librarian.login}")
            break
        else:
            print("Niepoprawna opcja. Spróbuj ponownie.")


def run_program():
    """Główna funkcja programu. Pozwala logować kolejnych użytkowników w jednej sesji."""
    while True:
        logged_user = login_user()

        if logged_user is None:
            break

        if isinstance(logged_user, Reader):
            reader_menu(logged_user)
        elif isinstance(logged_user, Librarian):
            librarian_menu(logged_user)

        continue_program = input("\nCzy chcesz zalogować innego użytkownika? (t/n): ").lower()

        if continue_program != "t":
            break

    print("Koniec programu.")


if __name__ == "__main__":
    run_program()
