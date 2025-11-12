from typing import List, Optional
from datetime import datetime, timedelta
from src.book import Book
from src.borrower import Borrower


class Library:
    def __init__(self, loan_days: int = 14):
        self.books: List[Book] = []
        self.borrowers: List[Borrower] = []
        self.loan_days = loan_days

    # Book management
    def add_book(self, book: Book):
        # if ISBN exists, update quantity
        existing = self.find_book_by_isbn(book.isbn)
        if existing:
            existing.quantity += book.quantity
        else:
            self.books.append(book)

    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def update_book(self, isbn: str, **kwargs) -> bool:
        b = self.find_book_by_isbn(isbn)
        if not b:
            return False
        b.update(**kwargs)
        return True

    def remove_book(self, isbn: str) -> bool:
        b = self.find_book_by_isbn(isbn)
        if b:
            self.books.remove(b)
            return True
        return False

    # Borrower management
    def add_borrower(self, borrower: Borrower):
        if self.find_borrower(borrower.membership_id):
            raise ValueError("Borrower with this membership ID already exists")
        self.borrowers.append(borrower)

    def find_borrower(self, membership_id: str) -> Optional[Borrower]:
        for br in self.borrowers:
            if br.membership_id == membership_id:
                return br
        return None

    def update_borrower(self, membership_id: str, **kwargs) -> bool:
        br = self.find_borrower(membership_id)
        if not br:
            return False
        if 'name' in kwargs:
            br.name = kwargs['name']
        if 'contact' in kwargs:
            br.contact = kwargs['contact']
        return True

    def remove_borrower(self, membership_id: str) -> bool:
        br = self.find_borrower(membership_id)
        if br:
            self.borrowers.remove(br)
            return True
        return False

    # Borrowing/Returning
    def borrow_book(self, membership_id: str, isbn: str) -> bool:
        br = self.find_borrower(membership_id)
        if not br:
            raise ValueError("Borrower not found")
        b = self.find_book_by_isbn(isbn)
        if not b:
            raise ValueError("Book not found")
        if b.quantity <= 0:
            return False
        b.quantity -= 1
        now = datetime.now()
        due = now + timedelta(days=self.loan_days)
        br.borrow(isbn=isbn, borrowed_on=now, due_date=due)
        return True

    def return_book(self, membership_id: str, isbn: str) -> bool:
        br = self.find_borrower(membership_id)
        if not br:
            raise ValueError("Borrower not found")
        success = br.return_book(isbn)
        if success:
            b = self.find_book_by_isbn(isbn)
            if b:
                b.quantity += 1
            return True
        return False

    # Search & availability
    def search_by_title(self, title: str) -> List[Book]:
        return [b for b in self.books if title.lower() in b.title.lower()]

    def search_by_author(self, author: str) -> List[Book]:
        return [b for b in self.books if author.lower() in b.author.lower()]

    def search_by_genre(self, genre: str) -> List[Book]:
        return [b for b in self.books if genre.lower() in b.genre.lower()]

    def list_books(self) -> List[Book]:
        return list(self.books)

    def list_borrowers(self) -> List[Borrower]:
        return list(self.borrowers)

    def check_overdue_for_borrower(self, membership_id: str):
        br = self.find_borrower(membership_id)
        if not br:
            raise ValueError("Borrower not found")
        now = datetime.now()
        return br.list_overdue(now)
