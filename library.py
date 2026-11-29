from book import Book


class Library:
    def __init__(self):
        self.books = []

    def find_book(self, title):
        normalized_title = title.strip().lower()
        for book in self.books:
            if book.title.strip().lower() == normalized_title:
                return book
        return None

    def add_book(self, title, author, year):
        if not title.strip() or not author.strip():
            message = "Ошибка: название и автор не должны быть пустыми."
            return message

        book = Book(title=title.strip(), author=author.strip(), year=year, status="доступна")
        self.books.append(book)
        return f"Книга добавлена: {book}"

    def show_books(self):
        if not self.books:
            return ["Библиотека пуста."]
        return [f"{index}. {book}" for index, book in enumerate(self.books, start=1)]

    def borrow_book(self, title: str):
        book = self.find_book(title)
        if book is None:
            return f"Книга «{title}» не найдена."

        if book.status == "выдана":
            return f"Нельзя выдать книгу «{book.title}»: она уже выдана."

        book.status = "выдана"
        return f"Вы взяли книгу «{book.title}»."

    def return_book(self, title: str):
        book = self.find_book(title)
        if book is None:
            return f"Книга «{title}» не найдена."

        if book.status != "выдана":
            return f"Нельзя вернуть книгу «{book.title}»: она не была выдана."

        book.status = "доступна"
        return f"Книга «{book.title}» возвращена в библиотеку."
