class BorrowRecord:
    """Each loan gets its own ID, even if the same person borrows the book again."""

    def __init__(self, record_id, book_id, member_id, returned=False):
        self.record_id = record_id
        self.book_id = book_id
        self.member_id = member_id
        self.returned = returned

    def is_active(self):
        return not self.returned

    def mark_returned(self):
        self.returned = True

    def display_info(self):
        status = "Returned" if self.returned else "Not returned"
        return (
            f"Record ID: {self.record_id} | Book ID: {self.book_id} | "
            f"Member ID: {self.member_id} | Status: {status}"
        )

    def get_details(self):
        return [self.record_id, self.book_id, self.member_id, self.returned]

    @classmethod
    def from_line(cls, line):
        # The saved values are separated by the | character.
        record, book, member, returned = line.split("|")
        return cls(int(record), int(book), int(member), returned == "1")
