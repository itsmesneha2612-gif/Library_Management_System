import library_logic

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Show Available Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Show Issued Books")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library_logic.show_books()

    elif choice == "2":
        library_logic.issue_book()

    elif choice == "3":
        library_logic.return_book()

    elif choice == "4":
        library_logic.show_issued()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")