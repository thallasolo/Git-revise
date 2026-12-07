class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed:
            print(f"'{self.title}' is already borrowed")
        else:
            self.is_borrowed = True
            print(f"'{self.title}' has been borrowed")

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"'{self.title}' has been returned")
        else:
            print(f"'{self.title}' was not borrowed")


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []          # ← THE LIST

    def borrow_book(self, book):
        if book.is_borrowed:
            print(f"Sorry, '{book.title}' is not available")
        else:
            book.borrow()
            self.borrowed_books.append(book)   # ← add to list

    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)   # ← remove from list
        else:
            print(f"You don't have '{book.title}'")


class Librarian(Member):
    def __init__(self, name):
        super().__init__(name)
        self.library_books = []           # ← another list

    def add_book(self, book):
        self.library_books.append(book)
        print(f"Librarian {self.name} added '{book.title}' to the library")




# ---- testing ----
librarian = Librarian("Priya")
book1 = Book("Atomic Habits", "James Clear")
book2 = Book("Deep Work", "Cal Newport")

member = Member("Whiskey")

librarian.add_book(book1)
librarian.add_book(book2)

member.borrow_book(book1)
member.borrow_book(book1)      # try borrowing again — should say not available
member.return_book(book1)
member.return_book(book1)      # try returning again — should say you don't have it 