
from app.models.book import Book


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
        keyword = keyword.lower().strip()

        # Step 1: Search by book title
        matches = []

        for book in self.books:
            if keyword in book.title.lower():
                matches.append(book)

        if matches:
            print("\nMatching Books:")
            for book in matches[:5]:
                book.display_info()
            return

        # Step 2: Map keywords to genres
        genre_keywords = {
            "fantasy": ["magic", "wizard", "dragon", "harry potter", "hobbit"],
            "classic": ["love", "romance", "pride", "prejudice"],
            "mystery": ["murder", "detective", "crime"],
            "thriller": ["suspense", "psychological", "verity"],
            "urdu novel": ["peer", "mushaf", "namal", "haalim"],
            "dystopian": ["future", "government", "1984", "hunger games"]
        }

        matched_genre = None

        for genre, words in genre_keywords.items():
            if any(word in keyword for word in words):
                matched_genre = genre
                break

        # Step 3: Show related books automatically
        if matched_genre:
            related = [
                book for book in self.books
                if book.genre.lower() == matched_genre
            ]

            print(f"\nRelated {matched_genre.title()} Books:")

            for book in related[:5]:
                book.display_info()

            return

        # Step 4: Ask user to choose a section if no keyword matches
        print("\nBook not found. Choose a section:")

        genres = list(dict.fromkeys(book.genre for book in self.books))

        for genre in genres:
            print("-", genre)

        section = input("\nChoose a section: ").strip().lower()

        related = [
            book for book in self.books
            if book.genre.lower() == section
        ]

        if related:
            print("\nRelated Books:")
            for book in related[:5]:
                book.display_info()
        else:
            print("No books found in this section.")



    def issue_book(self, book_id):
        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                if book.available:
                    book.available = False
                    print(f"'{book.title}' has been issued.")
                else:
                    print("Book is already issued.")
                return

        print("Book not found.")

    def return_book(self, book_id):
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
