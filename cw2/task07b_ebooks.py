# Task 7B: Inheritance and a collection of EBook objects.
# Book is repeated here so this program can run independently.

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

    # Optional transfer extension: average price of a collection.
    @classmethod
    def average_price(cls, books):
        if not books:
            return None
        total = 0
        for book in books:
            total += book.price
        return total / len(books)

    # Optional extension: apply a discount by matching author.
    @classmethod
    def discount_by_author(cls, books, author, percentage):
        if not 0 <= percentage <= 100:
            raise ValueError("Discount must be between 0 and 100.")
        for book in books:
            if book.author.lower() == author.lower():
                old_price = book.price
                book.price = round(old_price * (1 - percentage / 100), 2)
                print(f"{book.title}: £{old_price:.2f} -> £{book.price:.2f}")

class EBook(Book):
    def __init__(self, title, author, publisher, page_count, price,
                 file_size, file_format):
        super().__init__(title, author, publisher, page_count, price)
        self.file_size = float(file_size)
        self.file_format = file_format

    def __str__(self):
        return (super().__str__() + f", File size: {self.file_size:g} MB, "
                f"Format: {self.file_format}")

    # Optional extension: example supported formats.
    def is_supported_format(self):
        return self.file_format.lower() in ("pdf", "epub", "mobi")

def main():
    ebooks = []
    while True:
        choice = input("Add an EBook? (y/n): ").strip().lower()
        if choice == "n":
            break
        if choice != "y":
            print("Please enter y or n.")
            continue
        title = input("Title: ").strip()
        author = input("Author: ").strip()
        publisher = input("Publisher: ").strip()
        while True:
            try:
                pages = int(input("Page count: "))
                price = float(input("Price (£): "))
                size = float(input("File size (MB): "))
                if pages > 0 and 0 <= price < float("inf") and 0 < size < float("inf"):
                    break
            except ValueError:
                pass
            print("Enter valid numeric values.")
        file_format = input("File format: ").strip()
        ebooks.append(EBook(title, author, publisher, pages, price, size, file_format))
    print("\nEBook collection:")
    for ebook in ebooks:
        print(ebook)
    print("Number of EBooks:", len(ebooks))

if __name__ == "__main__":
    main()
