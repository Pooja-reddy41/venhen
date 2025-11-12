from dataclasses import dataclass, field
from typing import List, Tuple
from datetime import datetime

@dataclass
class BorrowedRecord:
    isbn: str
    borrowed_on: datetime
    due_date: datetime

@dataclass
class Borrower:
    name: str
    contact: str
    membership_id: str
    borrowed: List[BorrowedRecord] = field(default_factory=list)

    def update_contact(self, new_contact: str):
        self.contact = new_contact

    def borrow(self, isbn: str, borrowed_on: datetime, due_date: datetime):
        self.borrowed.append(BorrowedRecord(isbn=isbn, borrowed_on=borrowed_on, due_date=due_date))

    def return_book(self, isbn: str) -> bool:
        for i, rec in enumerate(self.borrowed):
            if rec.isbn == isbn:
                del self.borrowed[i]
                return True
        return False

    def list_overdue(self, now: datetime):
        return [rec for rec in self.borrowed if rec.due_date < now]
