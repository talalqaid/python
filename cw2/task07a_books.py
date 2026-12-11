# Task 7A: Book objects, file reading and appending.
import csv
from pathlib import Path

FILENAME = Path(__file__).with_name("books.txt")

class Book:
    def __init__(self, title, author, publisher, page_count, price):
        self.title = title
        self.author = author
        self.publisher = publisher
        self.page_count = int(page_count)
        self.price = float(price)

    def __str__(self):
        return (f"Title: {self.title}, Author: {self.author}, "
                f"Publisher: {self.publisher}, Pages: {self.page_count}, "
                f"Price: £{self.price:.2f}")

def read_books(filename):
    books = []
    with open(filename, "r", encoding="utf-8", newline="") as file:
        for row in csv.reader(file):
            if row:
                title, author, publisher, pages, price = row
                books.append(Book(title, author, publisher, pages, price))
    return books

def append_book(filename, book):
    with open(filename, "a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([book.title, book.author, book.publisher,
                         book.page_count, book.price])

def main():
    books = read_books(FILENAME)
    for book in books:
        print(book)
    if input("Add a new book? (y/n): ").strip().lower() == "y":
        title = input("Title: ").strip()
        author = input("Author: ").strip()
        publisher = input("Publisher: ").strip()
        while True:
            try:
                pages = int(input("Page count: "))
                price = float(input("Price (£): "))
                if pages > 0 and 0 <= price < float("inf"):
                    break
            except ValueError:
                pass
            print("Enter a positive page count and non-negative finite price.")
        book = Book(title, author, publisher, pages, price)
        append_book(FILENAME, book)
        books.append(book)
        print("Book added:", book)

if __name__ == "__main__":
    main()
