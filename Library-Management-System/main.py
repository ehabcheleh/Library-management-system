from library import Library


def show_menu():
    print("""
===== LIBRARY MANAGEMENT SYSTEM =====
1. View books
2. Add a book
3. Remove a book
4. Register a member
5. View members
6. Borrow a book
7. Return a book
8. View borrowing records
9. Exit""")


def add_book(library):
    title = input("Enter the book title: ").strip()
    author = input("Enter the author's name: ").strip()

    if not title or not author:
        print("Title and author cannot be empty.")
    elif "|" in title or "|" in author:
        print("Please do not use the | character in book details.")
    else:
        book_id = library.add_book(title, author)
        print(f"Book added. Its ID is {book_id}.")


def register_member(library):
    name = input("Enter the member's name: ").strip()
    email = input("Enter the member's email: ").strip()

    if not name or not email:
        print("Name and email cannot be empty.")
    elif "|" in name or "|" in email:
        print("Please do not use the | character in member details.")
    else:
        member_id = library.register_member(name, email)
        print(f"Member registered. Their ID is {member_id}.")


def read_id(prompt, error):
    try:
        return int(input(prompt))
    except ValueError:
        print(error)
        return None


def borrow_book(library):
    error = "Please enter valid numbers for the IDs."

    book_id = read_id("Enter the book ID: ", error)
    if book_id is None:
        return

    member_id = read_id("Enter the member ID: ", error)
    if member_id is None:
        return

    record_id = library.borrow_book(book_id, member_id)

    if record_id is not None:
        print(f"Book borrowed. Your record ID is {record_id}.")


def main():
    library = Library()
    print("Welcome to the Library Management System!")

    while True:
        show_menu()
        choice = input("Choose an option (1-9): ").strip()

        if choice == "1":
            library.display_books()
        elif choice == "2":
            add_book(library)
        elif choice == "3":
            book_id = read_id(
                "Enter the book ID to remove: ",
                "Please enter a valid number for the book ID."
            )

            if book_id is None:
                continue

            if library.remove_book(book_id):
                print("Book removed successfully.")
            else:
                print("Book was not found or is currently borrowed.")

        elif choice == "4":
            register_member(library)
        elif choice == "5":
            library.display_members()
        elif choice == "6":
            borrow_book(library)
        elif choice == "7":
            record_id = read_id(
                "Enter the borrowing record ID: ",
                "Please enter a valid number for the record ID."
            )

            if record_id is None:
                continue

            if library.return_book(record_id):
                print("Book returned successfully.")
            else:
                print("Active borrowing record not found.")

        elif choice == "8":
            library.display_borrow_records()
        elif choice == "9":
            print("Thank you for using the Library Management System.")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 9.")


if __name__ == "__main__":
    main()
