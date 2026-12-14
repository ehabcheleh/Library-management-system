from book import Book
from borrow_record import BorrowRecord
from member import Member


def read_file(filename, item_type):
    items = []

    try:
        with open(filename, encoding="utf-8") as file:
            for number, line in enumerate(file, 1):
                if not line.strip():
                    continue

                try:
                    items.append(item_type.from_line(line.strip()))
                except ValueError:
                    print(f"Skipped line {number} in {filename}.")

    except FileNotFoundError:
        # The files are created when the first item is saved.
        return []

    return items


def write_file(filename, items):
    with open(filename, "w", encoding="utf-8") as file:
        for item in items:
            fields = item.get_details()

            # Save True and False as 1 and 0, like the existing text files.
            if isinstance(fields[-1], bool):
                fields[-1] = int(fields[-1])

            print(*fields, sep="|", file=file)


def show_list(items, empty_message):
    if not items:
        print(empty_message)

    for item in items:
        print(item.display_info())


class Library:
    def __init__(self):
        self.load_data()

    def load_data(self):
        # Load the saved information when the library starts.
        self.books = read_file("books.txt", Book)
        self.members = read_file("members.txt", Member)
        self.borrow_records = read_file("borrow_records.txt", BorrowRecord)

    def save_data(self):
        # Keep the text files updated after changes.
        write_file("books.txt", self.books)
        write_file("members.txt", self.members)
        write_file("borrow_records.txt", self.borrow_records)

    def get_next_book_id(self):
        # Use the highest ID so removed books do not cause ID repeats.
        return max((book.book_id for book in self.books), default=0) + 1

    def add_book(self, title, author):
        book_id = self.get_next_book_id()
        self.books.append(Book(book_id, title, author))
        self.save_data()
        return book_id

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book

        return None

    def remove_book(self, book_id):
        book = self.find_book(book_id)

        # Borrowed books cannot be removed from the library.
        if book is None or not book.available:
            return False

        self.books.remove(book)
        self.save_data()
        return True

    def display_books(self):
        show_list(self.books, "There are no books in the library.")

    def get_next_member_id(self):
        return max(
            (member.member_id for member in self.members),
            default=0
        ) + 1

    def register_member(self, name, email):
        member_id = self.get_next_member_id()
        self.members.append(Member(member_id, name, email))
        self.save_data()
        return member_id

    def find_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member

        return None

    def display_members(self):
        show_list(self.members, "There are no registered members.")

    def get_next_record_id(self):
        ids = [loan.record_id for loan in self.borrow_records]
        return max(ids, default=0) + 1

    def borrow_book(self, book_id, member_id):
        book = self.find_book(book_id)

        if book is None:
            print("Book not found.")
            return

        if self.find_member(member_id) is None:
            print("Member not found.")
            return

        if not book.borrow():
            print("This book is already borrowed.")
            return

        record_id = self.get_next_record_id()
        self.borrow_records.append(
            BorrowRecord(record_id, book_id, member_id)
        )
        self.save_data()
        return record_id

    def return_book(self, record_id):
        for loan in self.borrow_records:
            if loan.record_id != record_id or not loan.is_active():
                continue

            book = self.find_book(loan.book_id)

            if book is not None:
                book.return_book()

            loan.mark_returned()
            self.save_data()
            return True

        return False

    def display_borrow_records(self):
        show_list(
            self.borrow_records,
            "There are no borrowing records."
        )
