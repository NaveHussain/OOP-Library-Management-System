
Library System

A simple Python library management system that allows users to manage books, members, rentals, and returns. It also tracks late returns and applies fines.

---

Features

1. Book Management
- Add new books to the library.
- Check if a book is available before renting.

2. Member Management
- Register new library members with their name and phone number.
- Maintain a list of all registered members.

3. Rent Books
- Rent a book if it is available.
- Choose rental duration: 10 days, 30 days, 3 months, 6 months, or 1 year.
- Automatically sets a return date based on rental duration.

4. Return Books
- Return rented books.
- Checks if the book is returned on time.
- If returned late, a $70 fine is applied.
- Resets the return date after returning a book.

---

How to Use
1. Run library.py in Python 3.
2. Follow the menu:
    - Press 1 if you are a member, 2 to register as a new member, or q to quit.
    - Members can:
        - Rent a book
        - Return a book
        - Update their profile
3. Input book and member details as prompted.

---

Dependencies
- Python 3.x
- Uses datetime module (built-in)

---


