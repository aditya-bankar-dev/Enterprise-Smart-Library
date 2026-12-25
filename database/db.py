import threading


class Database:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(Database, cls).__new__(cls)
                cls._instance.reset()
        return cls._instance

    def reset(self):
        self.users = {
            "U101": {
                "user_id": "U101",
                "name": "Alice Johnson",
                "role": "Student",
                "active_loans": 0
            },
            "U102": {
                "user_id": "U102",
                "name": "Dr. Robert Smith",
                "role": "Faculty",
                "active_loans": 0
            }
        }

        self.books = {
            "B001": {
                "book_id": "B001",
                "title": "Cloud Native DevOps Architecture",
                "author": "Linus Torvalds",
                "isbn": "978-0134685991",
                "available_copies": 5
            },
            "B002": {
                "book_id": "B002",
                "title": "Continuous Delivery Principles",
                "author": "Jez Humble & David Farley",
                "isbn": "978-0321601919",
                "available_copies": 3
            }
        }

        self.loans = []
        self.loan_counter = 1


db = Database()
