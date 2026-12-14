class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

    def display_info(self):
        # Show whether the book can currently be borrowed.
        status = "Available" if self.available else "Borrowed"
        return (
            f"ID: {self.book_id} | Title: {self.title} | "
            f"Author: {self.author} | Status: {status}"
        )

    def check_availability(self):
        return self.available

    def borrow(self):
        # A book cannot be borrowed if someone already has it.
        if not self.available:
            return False

        self.available = False
        return True

    def return_book(self):
        # Only change the status if the book was borrowed.
        if self.available:
            return False

        self.available = True
        return True

    def get_details(self):
        return [self.book_id, self.title, self.author, self.available]

    @classmethod
    def from_line(cls, line):
        # Read the saved book details from one line in the text file.
        book_id, title, author, available = line.split("|")
        return cls(int(book_id), title, author, available == "1")
