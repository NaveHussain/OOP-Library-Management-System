from abc import ABC, abstractmethod
from datetime import datetime, timedelta


class Book(ABC):
    @abstractmethod
    def info(self):
        pass


class Member(ABC):
    @abstractmethod
    def profile(self):
        pass


class Rent(ABC):
    @abstractmethod
    def rent_process(self):
        pass


class ReturnBook(ABC):
    @abstractmethod
    def book_return(self):
        pass


class Library(Book, Member, Rent, ReturnBook):
    def __init__(self):
        self.books = []
        self.members = []
        self.return_date = None  # Track the due date

    def info(self):
        book_name = input("Enter the name of the book: ")
        author = input("Enter the author of the book: ")

        if (book_name, author) in self.books:
            print("Book available")
            self.rent_process()
        else:
            print("Not available, adding it to library...")
            self.books.append((book_name, author))

    def profile(self):
        name = input("Enter your full name: ")
        phone = input("Enter your phone number: ")
        self.members.append({"name": name, "phone": phone})
        print(f"Member registered: {name} ({phone})")

    def rent_process(self):
        print("\nSelect how long you want to rent:")
        print("1. 10 days")
        print("2. 30 days")
        print("3. 3 months")
        print("4. 6 months")
        print("5. 1 year")

        choice = input("Enter your choice (1–5): ")
        today = datetime.now()

        if choice == "1":
            self.return_date = today + timedelta(days=10)
        elif choice == "2":
            self.return_date = today + timedelta(days=30)
        elif choice == "3":
            self.return_date = today + timedelta(days=90)
        elif choice == "4":
            self.return_date = today + timedelta(days=180)
        elif choice == "5":
            self.return_date = today + timedelta(days=365)
        else:
            print("Invalid choice, please try again.")
            return

        print(f" Book rented on {today.strftime('%Y-%m-%d')}")
        print(f" Please return by {self.return_date.strftime('%Y-%m-%d')}")

    def book_return(self):
        if self.return_date is None:
            print("No book is currently rented.")
            return

        today = datetime.now()
        print(f"Returning book on {today.strftime('%Y-%m-%d')}")

        if today > self.return_date:
            print("Book is late! You have a $70 fine.")
        else:
            print("Book returned on time. Thank you!")

        # Reset the return date after returning
        self.return_date = None


# ------------------- Menu loop -------------------
l = Library()

while True:
    print("\nWelcome to our Library ")
    m = input("Are you a library member? Press 1 if yes, 2 if no, q to quit: ")

    if m == "1":
        print("Pick an option:")
        print("1. Rent\n2. Return\n3. Profile")
        i = input("Your choice: ")

        if i == "1":
            l.info()
        elif i == "2":
            l.book_return()
        elif i == "3":
            l.profile()
        else:
            print("Invalid option.")

    elif m == "2":
        l.profile()

    elif m.lower() == "q":
        print("Exiting library system. Goodbye!")
        break

    else:
        print("Invalid input.")
