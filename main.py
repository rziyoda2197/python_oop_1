class Book:
    total_books = 0

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        Book.total_books += 1

    def info(self):
        return f"Kitob: {self.title} | Muallif: {self.author} | Umumiy kitoblar: {Book.total_books}"

b1 = Book("Python asoslari", "Guido van Rossum", "12345")
b2 = Book("Django", "Adrian Holovaty", "67890")
print(b1.info())
