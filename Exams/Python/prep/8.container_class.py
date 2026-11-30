class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book : Book):
        self.books.append(book)

    def display_books(self):
        for book in self.books:
            print(book.title)


l = Library()
l.add_book(Book("book 1", "author 1"))
l.add_book(Book("book 2", "author 2"))
l.display_books()