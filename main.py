
from app.book_data import create_library


def main():
    library = create_library()

    while True:
        print("\n" + "=" * 40)
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1. Show All Books")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Total Books")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            library.show_books()

        elif choice == "2":
            keyword = input("Enter book title or ID: ")
            library.search_book(keyword)

        elif choice == "3":
            book_id = input("Enter book ID to issue: ")
            library.issue_book(book_id)

        elif choice == "4":
            book_id = input("Enter book ID to return: ")
            library.return_book(book_id)

        elif choice == "5":
            library.total_books()

        elif choice == "6":
            print("Thank you for using the Library Management System!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
