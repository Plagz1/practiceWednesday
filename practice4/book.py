from abc import ABC, abstractmethod
from datetime import datetime

class Printable(ABC):
    @abstractmethod
    def print_info(self):
        pass

class Book(Printable):
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def info(self):
        return f"'{self.title}' by {self.author}, {self.year}"

    def print_info(self):
        print(self.info())

    def __str__(self):
        return self.info()

    def __eq__(self, other):
        if isinstance(other, Book):
            return (self.title == other.title and
                    self.author == other.author and
                    self.year == other.year)
        return False

    @property
    def age(self):
        current_year = datetime.now().year
        return current_year - self.year

    @classmethod
    def from_string(cls, book_str):
        parts = book_str.split(',', 2)
        if len(parts) != 3:
            raise ValueError("Строка должна содержать ровно три части: 'Название, Автор, Год'")
        title = parts[0].strip()
        author = parts[1].strip()
        year = int(parts[2].strip())
        return cls(title, author, year)

# Создание обычным способом
book1 = Book("1984", "George Orwell", 1949)
print(book1)

# Создание из строки
book2 = Book.from_string("The Great Gatsby, F. Scott Fitzgerald, 1925")
print(book2)

# Сравнение книг
book3 = Book("1984", "George Orwell", 1949)
print(book1 == book3)