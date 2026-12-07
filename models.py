"""Books and members. Members use runtime polymorphism:
each subclass overrides the same methods with its own rules."""
from datetime import date, timedelta


class Book:
    def __init__(self, isbn, title, author, available=True):
        self.isbn, self.title, self.author, self.available = isbn, title, author, available

    def to_dict(self):
        return vars(self).copy()

    @staticmethod
    def from_dict(d):
        return Book(**d)

    def __str__(self):
        status = "Available" if self.available else "Issued"
        return f"[{self.isbn}] {self.title} by {self.author} - {status}"


class Member:
    """Base member. Subclasses override the policy methods."""
    kind = "member"

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name

    def max_books(self):
        return 2

    def loan_days(self):
        return 14

    def fine_per_day(self):
        return 5.0

    def due_date(self, issue_date):
        return issue_date + timedelta(days=self.loan_days())

    def calculate_fine(self, due, returned):
        late = (returned - due).days
        return max(0, late) * self.fine_per_day()

    def to_dict(self):
        return {"kind": self.kind, "member_id": self.member_id, "name": self.name}

    def __str__(self):
        return (f"{self.kind.title()} {self.name} ({self.member_id}) - "
                f"up to {self.max_books()} books, {self.loan_days()} days")


class StudentMember(Member):
    kind = "student"
    def max_books(self): return 3
    def loan_days(self): return 14
    def fine_per_day(self): return 2.0


class FacultyMember(Member):
    kind = "faculty"
    def max_books(self): return 10
    def loan_days(self): return 60
    def fine_per_day(self): return 1.0


class GuestMember(Member):
    kind = "guest"
    def max_books(self): return 1
    def loan_days(self): return 7
    def fine_per_day(self): return 10.0


MEMBER_TYPES = {c.kind: c for c in (Member, StudentMember, FacultyMember, GuestMember)}


def member_from_dict(d):
    cls = MEMBER_TYPES.get(d.get("kind"), Member)
    return cls(d["member_id"], d["name"])
