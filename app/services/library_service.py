from database.db import db
from datetime import datetime


class LibraryService:

    @staticmethod
    def add_user(user_id, name, role):
        if user_id in db.users:
            raise ValueError("User already exists")

        if role not in ["Student", "Faculty"]:
            raise ValueError("Invalid user role")

        user = {
            "user_id": user_id,
            "name": name,
            "role": role,
            "active_loans": 0
        }

        db.users[user_id] = user
        return user

    @staticmethod
    def get_user(user_id):
        user = db.users.get(user_id)

        if not user:
            raise ValueError("User not found")

        return user

    @staticmethod
    def delete_user(user_id):
        user = LibraryService.get_user(user_id)

        if user["active_loans"] > 0:
            raise ValueError("Cannot delete user with active loans")

        del db.users[user_id]
        return True

    @staticmethod
    def add_book(book_id, title, author, isbn, copies):
        if book_id in db.books:
            raise ValueError("Book already exists")

        if copies <= 0:
            raise ValueError("Copies must be greater than zero")

        book = {
            "book_id": book_id,
            "title": title,
            "author": author,
            "isbn": isbn,
            "available_copies": copies
        }

        db.books[book_id] = book
        return book

    @staticmethod
    def get_book(book_id):
        book = db.books.get(book_id)

        if not book:
            raise ValueError("Book not found")

        return book

    @staticmethod
    def search_books(keyword=""):
        keyword = keyword.lower()

        return [
            book for book in db.books.values()
            if keyword in book["title"].lower()
            or keyword in book["author"].lower()
        ]

    @staticmethod
    def borrow_book(user_id, book_id):
        user = LibraryService.get_user(user_id)
        book = LibraryService.get_book(book_id)

        limit = 3 if user["role"] == "Student" else 5

        if user["active_loans"] >= limit:
            raise ValueError("Borrowing limit reached")

        if book["available_copies"] <= 0:
            raise ValueError("Book not available")

        loan = {
            "loan_id": f"L-{db.loan_counter:04d}",
            "user_id": user_id,
            "book_id": book_id,
            "status": "BORROWED",
            "borrowed_at": datetime.now().isoformat(),
            "returned_at": None
        }

        db.loan_counter += 1
        db.loans.append(loan)

        book["available_copies"] -= 1
        user["active_loans"] += 1

        return loan

    @staticmethod
    def return_book(loan_id):
        loan = next(
            (
                item for item in db.loans
                if item["loan_id"] == loan_id
                and item["status"] == "BORROWED"
            ),
            None
        )

        if not loan:
            raise ValueError("Active loan not found")

        loan["status"] = "RETURNED"
        loan["returned_at"] = datetime.now().isoformat()

        db.books[loan["book_id"]]["available_copies"] += 1
        db.users[loan["user_id"]]["active_loans"] -= 1

        return loan

    @staticmethod
    def get_borrow_history(user_id=None):
        if user_id:
            LibraryService.get_user(user_id)

            return [
                loan for loan in db.loans
                if loan["user_id"] == user_id
            ]

        return db.loans
