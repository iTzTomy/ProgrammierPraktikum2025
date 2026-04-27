from dataclasses import dataclass

# A1

@dataclass(order=True) # A4
class Book:
    title: str
    authors: list[str]
    year: int
    isbn: str
    language: str = "en" # A8

# A2

shelf: list[Book] = [
    Book("Learning Python", ["Mark Lutz"], 2013, "978-1449355739"),
    Book("Head First Python", ["Paul Barry"], 2023, "978-1492051299"),
    Book("Python Crash Course", ["Eric Matthes"], 2019, "978-1593279288")
]

# A3

print(shelf[0].title)

# A4

print("\nUnsortiert:")
for book in shelf:
    print(book.title)

shelf.sort()

print("\nSortiert:")
for book in shelf:
    print(book.title)

# A5

print("\nVor der Änderung des Jahres:")
for book in shelf:
    print(book.title, book.year)

shelf[0].year = 2026

print("\nNach der Änderung des Jahres:")
for book in shelf:
    print(book.title, book.year)

# A6

@dataclass(order=True, frozen=True)
class ArchiveBook:
    title: str
    authors: list[str]
    year: int
    isbn: str

archive_book = ArchiveBook("Head First Python", ["Paul Barry"], 2023, "978-1492051299")

# A7

try:
    archive_book.year = 2026
except Exception as error:
    print("\nError:", error)

# A9

deBook = Book("This is a Book", ["John Doe"], 2025, "123456789", "de")


print(f"\n{deBook.title} {deBook.language}")

# A10

invalid_year = Book("Head First Python", ["Paul Barry"], 2023, "978-1492051299")

invalid_year.year='Zweitausendsechzehn'

print(f"\n{invalid_year}")