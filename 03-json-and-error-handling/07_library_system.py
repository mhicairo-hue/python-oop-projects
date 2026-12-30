import json


class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def display(self):
        print(f"ID: {self.book_id} | Title: {self.title} | Author: {self.author}")

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author
        }


class Library:
    def __init__(self, filename="books.json"):
        self.filename = filename
        self.books = []

    def add_book(self, book):
        if self.find_book(book.book_id) is not None:
            raise ValueError("Book ID already exists.")
        self.books.append(book)

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def remove_book(self, book_id):
        book = self.find_book(book_id)
        if book is None:
            raise LookupError("Book not found.")
        self.books.remove(book)

    def display_books(self):
        if not self.books:
            print("No books in the library.")
            return
        for book in self.books:
            book.display()

    def save_books(self):
        data = [b.to_dict() for b in self.books]
        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_books(self):
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
            self.books = [
                Book(item["book_id"], item["title"], item["author"])
                for item in data
            ]
        except FileNotFoundError:
            print("No saved library data found.")
        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("Saved library data is corrupted.")


def main():
    library = Library()
    library.load_books()

    while True:
        print("\n--- Library System ---")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Remove Book")
        print("5. Save Books")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            try:
                book_id = int(input("Enter Book ID: "))
                title = input("Enter Title: ").strip()
                author = input("Enter Author: ").strip()
                if not title or not author:
                    raise ValueError("Title and author cannot be empty.")
                library.add_book(Book(book_id, title, author))
                print("Book added successfully!")
            except ValueError as e:
                print("Error:", e)

        elif choice == "2":
            library.display_books()

        elif choice == "3":
            try:
                book_id = int(input("Enter Book ID to search: "))
                book = library.find_book(book_id)
                if book:
                    book.display()
                else:
                    print("Book not found.")
            except ValueError:
                print("Error: Invalid Book ID.")

        elif choice == "4":
            try:
                book_id = int(input("Enter Book ID to remove: "))
                library.remove_book(book_id)
                print("Book removed successfully!")
            except ValueError:
                print("Error: Invalid Book ID.")
            except LookupError as e:
                print("Error:", e)

        elif choice == "5":
            library.save_books()
            print("Books saved to JSON.")

        elif choice == "6":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()