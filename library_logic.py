from library_data import library, issued_books
from datetime import datetime


# Show available books
def show_books():
    print("\nAvailable Books:")
    for book, info in library.items():
        if info["available"]:
            print("-", book)


# Issue book
def issue_book():
    name = input("Enter student name: ")
    book = input("Enter book name: ")

    if book in library and library[book]["available"]:
        days = int(input("Enter number of days: "))
        issue_date = datetime.now()

        library[book]["available"] = False
        issued_books[book] = {
            "student": name,
            "days": days,
            "issue_date": issue_date
        }

        print("Book issued successfully!")
    else:
        print("Book not available!")


# Return book
def return_book():
    book = input("Enter book name to return: ")

    if book in issued_books:
        record = issued_books[book]
        issue_date = record["issue_date"]
        allowed_days = record["days"]

        return_date = datetime.now()
        actual_days = (return_date - issue_date).days

        fine = 0

        if actual_days > allowed_days:
            extra_days = actual_days - allowed_days

            # Fine calculation
            fine = extra_days * 10 * (extra_days // 7 + 1)

        print("Total Fine: ₹", fine)

        library[book]["available"] = True
        del issued_books[book]

        print("Book returned successfully!")
    else:
        print("Invalid book name!")


# Show issued books
def show_issued():
    print("\nIssued Books:")

    if len(issued_books) == 0:
        print("No books issued.")
    else:
        for book, info in issued_books.items():
            print(f"{book} issued to {info['student']} for {info['days']} days")