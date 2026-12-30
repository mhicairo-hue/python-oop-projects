from abc import ABC, abstractmethod

class LibraryItem(ABC):
    @abstractmethod
    def display_info(self):
        pass

class Book(LibraryItem):
    def __init__(self, title, author):
        self.title, self.author = title, author

    def display_info(self):
        print("Book:", self.title, "| Author:", self.author)

class Magazine(LibraryItem):
    def __init__(self, title, issue):
        self.title, self.issue = title, issue

    def display_info(self):
        print("Magazine:", self.title, "| Issue:", self.issue)

for item in [Book("Python Basics", "Ali Ahmed"),
             Magazine("Tech World", 25)]:
    item.display_info()