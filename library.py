"""Core logic: issue books, compute deadlines, accept returns."""
from datetime import date
from models import Book, member_from_dict
from exceptions import (BookNotFoundError, MemberNotFoundError, BookUnavailableError,
                         BorrowLimitExceededError, InvalidReturnError)
import storage


class Library:
    def __init__(self, data_file="library_data.json", log_file="transactions.log"):
        self.data_file, self.log_file = data_file, log_file
        data = storage.load_data(data_file)
        self.books = {b["isbn"]: Book.from_dict(b) for b in data["books"]}
        self.members = {m["member_id"]: member_from_dict(m) for m in data["members"]}
        self.loans = data["loans"]  # list of dicts

    def save(self):
        storage.save_data(self.data_file, {
            "books": [b.to_dict() for b in self.books.values()],
            "members": [m.to_dict() for m in self.members.values()],
            "loans": self.loans,
        })

    def add_book(self, book):
        self.books[book.isbn] = book
        self.save()

    def add_member(self, member):
        self.members[member.member_id] = member
        self.save()

    def _get_book(self, isbn):
        if isbn not in self.books:
            raise BookNotFoundError(f"No book with ISBN {isbn}")
        return self.books[isbn]

    def _get_member(self, mid):
        if mid not in self.members:
            raise MemberNotFoundError(f"No member with ID {mid}")
        return self.members[mid]

    def active_loans(self, member_id):
        return [l for l in self.loans if l["member_id"] == member_id and l["returned"] is None]

    def issue_book(self, member_id, isbn, issue_date=None):
        issue_date = issue_date or date.today()
        member, book = self._get_member(member_id), self._get_book(isbn)
        if not book.available:
            raise BookUnavailableError(f"'{book.title}' is already issued")
        if len(self.active_loans(member_id)) >= member.max_books():  # polymorphic
            raise BorrowLimitExceededError(f"{member.name} reached limit of {member.max_books()}")
        due = member.due_date(issue_date)  # polymorphic
        book.available = False
        self.loans.append({"member_id": member_id, "isbn": isbn,
                           "issued": issue_date.isoformat(), "due": due.isoformat(),
                           "returned": None, "fine": 0})
        self.save()
        storage.append_log(self.log_file, f"{issue_date} ISSUE {isbn} -> {member_id} due {due}")
        return due

    def return_book(self, member_id, isbn, return_date=None):
        return_date = return_date or date.today()
        member, book = self._get_member(member_id), self._get_book(isbn)
        loan = next((l for l in self.active_loans(member_id) if l["isbn"] == isbn), None)
        if loan is None:
            raise InvalidReturnError(f"{member.name} has not borrowed ISBN {isbn}")
        due = date.fromisoformat(loan["due"])
        if return_date < date.fromisoformat(loan["issued"]):
            raise InvalidReturnError("Return date is before issue date")
        fine = member.calculate_fine(due, return_date)  # polymorphic
        loan["returned"], loan["fine"] = return_date.isoformat(), fine
        book.available = True
        self.save()
        storage.append_log(self.log_file, f"{return_date} RETURN {isbn} <- {member_id} fine {fine}")
        return fine
