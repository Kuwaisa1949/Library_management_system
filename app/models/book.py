
class Book:
    def __init__(self, book_id, title, author, genre, year, description=""):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.description = description
        self.available = True

    def display_info(self):
        status = "Available" if self.available else "Issued"
        print(f"ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Genre: {self.genre}")
        print(f"Year: {self.year}")
        print(f"Description: {self.description}")
        print(f"Status: {status}")
        print("-" * 40)
