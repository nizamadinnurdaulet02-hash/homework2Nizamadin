class Book:
    def __init__(self, title, author, isbn, copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies

    def is_available(self):
        return self.copies > 0

    def borrow(self):
        if self.is_available():
            self.copies -= 1
            return True
        return False

    def return_book(self):
        self.copies += 1


class Reader:
    def __init__(self, name, reader_id):
        self.name = name
        self.reader_id = reader_id
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)


class Library:
    def __init__(self):
        self.books = []
        self.readers = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, isbn):
        self.books = [b for b in self.books if b.isbn != isbn]

    def register_reader(self, reader):
        self.readers.append(reader)

    def remove_reader(self, reader_id):
        self.readers = [r for r in self.readers if r.reader_id != reader_id]

    def lend_book(self, reader_id, isbn):
        reader = next((r for r in self.readers if r.reader_id == reader_id), None)
        book = next((b for b in self.books if b.isbn == isbn), None)
        if reader and book and book.is_available():
            if book.borrow():
                reader.borrow_book(book)
                print(f"{reader.name} взял книгу '{book.title}'.")
            else:
                print(f"Книга '{book.title}' недоступна.")
        else:
            print("Ошибка: книга или читатель не найдены.")

    def return_book(self, reader_id, isbn):
        reader = next((r for r in self.readers if r.reader_id == reader_id), None)
        book = next((b for b in self.books if b.isbn == isbn), None)
        if reader and book:
            reader.return_book(book)
            book.return_book()
            print(f"{reader.name} вернул книгу '{book.title}'.")
        else:
            print("Ошибка при возврате книги.")


if __name__ == "__main__":
    library = Library()

    book1 = Book("1984", "Джордж Оруэлл", "12345", 3)
    book2 = Book("Мастер и Маргарита", "М. Булгаков", "67890", 2)

    library.add_book(book1)
    library.add_book(book2)

    reader1 = Reader("Алия", 1)
    reader2 = Reader("Ерлан", 2)

    library.register_reader(reader1)
    library.register_reader(reader2)

    library.lend_book(1, "12345")
    library.lend_book(2, "67890")

    library.return_book(1, "12345")
