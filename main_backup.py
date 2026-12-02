class Book:
    def __init__(self, book_id, title, author, genre, year):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.available = True

    def display_info(self):
        status = "Available" if self.available else "Issued"
        print(f"ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Genre: {self.genre}")
        print(f"Year: {self.year}")
        print(f"Status: {status}")
        print("-" * 40)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        if not self.books:
            print("No books found.")
            return

        for book in self.books:
            book.display_info()

    def search_book(self, keyword):
        found = False
        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.book_id.lower():
                book.display_info()
                found = True

        if not found:
            print("Book not found.")

    def issue_book(self, book_id):
        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                if book.available:
                    book.available = False
                    print(f"'{book.title}' has been issued.")
                else:
                    print("Book is already issued.")
                return
        print("Book not found.")    def return_book(self, book_id):
        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                if not book.available:
                    book.available = True
                    print(f"'{book.title}' has been returned.")
                else:
                    print("This book was not issued.")
                return
        print("Book not found.")

    def total_books(self):
        print(f"Total Books in Library: {len(self.books)}")


library = Library()

# ---------- Fantasy ----------
library.add_book(Book("F101", "Harry Potter and the Philosopher's Stone", "J.K. Rowling", "Fantasy", 1997))
library.add_book(Book("F102", "Harry Potter and the Chamber of Secrets", "J.K. Rowling", "Fantasy", 1998))
library.add_book(Book("F103", "The Hobbit", "J.R.R. Tolkien", "Fantasy", 1937))
library.add_book(Book("F104", "The Fellowship of the Ring", "J.R.R. Tolkien", "Fantasy", 1954))
library.add_book(Book("F105", "The Two Towers", "J.R.R. Tolkien", "Fantasy", 1954))
library.add_book(Book("F106", "The Return of the King", "J.R.R. Tolkien", "Fantasy", 1955))
library.add_book(Book("F107", "The Lion, the Witch and the Wardrobe", "C.S. Lewis", "Fantasy", 1950))
library.add_book(Book("F108", "Eragon", "Christopher Paolini", "Fantasy", 2002))
library.add_book(Book("F109", "Percy Jackson and the Lightning Thief", "Rick Riordan", "Fantasy", 2005))
library.add_book(Book("F110", "A Game of Thrones", "George R.R. Martin", "Fantasy", 1996))

# ---------- Classics ----------
library.add_book(Book("C101", "Pride and Prejudice", "Jane Austen", "Classic", 1813))
library.add_book(Book("C102", "Jane Eyre", "Charlotte Bronte", "Classic", 1847))
library.add_book(Book("C103", "Wuthering Heights", "Emily Bronte", "Classic", 1847))
library.add_book(Book("C104", "Great Expectations", "Charles Dickens", "Classic", 1861))
library.add_book(Book("C105", "Oliver Twist", "Charles Dickens", "Classic", 1838))
library.add_book(Book("C106", "Moby Dick", "Herman Melville", "Classic", 1851))
library.add_book(Book("C107", "The Adventures of Tom Sawyer", "Mark Twain", "Classic", 1876))
library.add_book(Book("C108", "Little Women", "Louisa May Alcott", "Classic", 1868))
library.add_book(Book("C109", "The Picture of Dorian Gray", "Oscar Wilde", "Classic", 1890))
library.add_book(Book("C110", "Frankenstein", "Mary Shelley", "Classic", 1818))

# ---------- Mystery / Thriller ----------
library.add_book(Book("M101", "Murder on the Orient Express", "Agatha Christie", "Mystery", 1934))
library.add_book(Book("M102", "And Then There Were None", "Agatha Christie", "Mystery", 1939))
library.add_book(Book("M103", "The ABC Murders", "Agatha Christie", "Mystery", 1936))
library.add_book(Book("M104", "The Hound of the Baskervilles", "Arthur Conan Doyle", "Mystery", 1902))
library.add_book(Book("M105", "The Girl with the Dragon Tattoo", "Stieg Larsson", "Thriller", 2005))
library.add_book(Book("M106", "Gone Girl", "Gillian Flynn", "Thriller", 2012))
library.add_book(Book("M107", "The Silent Patient", "Alex Michaelides", "Thriller", 2019))
library.add_book(Book("M108", "The Da Vinci Code", "Dan Brown", "Thriller", 2003))
library.add_book(Book("M109", "Angels and Demons", "Dan Brown", "Thriller", 2000))
library.add_book(Book("M110", "Big Little Lies", "Liane Moriarty", "Thriller", 2014))

# ---------- Urdu Novels ----------
library.add_book(Book("U101", "Peer-e-Kamil", "Umera Ahmed", "Urdu Novel", 2004))
library.add_book(Book("U102", "Aab-e-Hayat", "Umera Ahmed", "Urdu Novel", 2014))
library.add_book(Book("U103", "Mushaf", "Nimra Ahmed", "Urdu Novel", 2011))
library.add_book(Book("U104", "Jannat Kay Pattay", "Nimra Ahmed", "Urdu Novel", 2012))
library.add_book(Book("U105", "Namal", "Nimra Ahmed", "Urdu Novel", 2017))
library.add_book(Book("U106", "Haalim", "Nimra Ahmed", "Urdu Novel", 2018))
library.add_book(Book("U107", "Amarbail", "Umera Ahmed", "Urdu Novel", 2003))
library.add_book(Book("U108", "La Hasil", "Umera Ahmed", "Urdu Novel", 2001))
library.add_book(Book("U109", "Raja Gidh", "Bano Qudsia", "Urdu Novel", 1981))
library.add_book(Book("U110", "Alipur Ka Aili", "Mumtaz Mufti", "Urdu Novel", 1961))

# ---------- Dystopian ----------
library.add_book(Book("D101", "1984", "George Orwell", "Dystopian", 1949))
library.add_book(Book("D102", "Animal Farm", "George Orwell", "Dystopian", 1945))
library.add_book(Book("D103", "Brave New World", "Aldous Huxley", "Dystopian", 1932))
library.add_book(Book("D104", "Fahrenheit 451", "Ray Bradbury", "Dystopian", 1953))
library.add_book(Book("D105", "The Hunger Games", "Suzanne Collins", "Dystopian", 2008))
library.add_book(Book("D106", "Catching Fire", "Suzanne Collins", "Dystopian", 2009))
library.add_book(Book("D107", "Mockingjay", "Suzanne Collins", "Dystopian", 2010))
library.add_book(Book("D108", "The Giver", "Lois Lowry", "Dystopian", 1993))
library.add_book(Book("D109", "Divergent", "Veronica Roth", "Dystopian", 2011))
library.add_book(Book("D110", "The Maze Runner", "James Dashner", "Dystopian", 2009))

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Show All Books")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Total Books")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        library.show_books()

    elif choice == "2":
        keyword = input("Enter Book ID or Title: ")
        library.search_book(keyword)

    elif choice == "3":
        book_id = input("Enter Book ID to issue: ")
        library.issue_book(book_id)

    elif choice == "4":
        book_id = input("Enter Book ID to return: ")
        library.return_book(book_id)

    elif choice == "5":
        library.total_books()

    elif choice == "6":
        print("Thank you for using the Library Management System.")
        break

    else:
        print("Invalid choice. Try again.")
        