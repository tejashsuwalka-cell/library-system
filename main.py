"""Menu-driven entry point."""
from datetime import date
from library import Library
from models import Book, StudentMember, FacultyMember, GuestMember
from exceptions import LibraryError

KINDS = {"1": StudentMember, "2": FacultyMember, "3": GuestMember}


def read_date(prompt):
    s = input(prompt + " (YYYY-MM-DD, blank = today): ").strip()
    return date.fromisoformat(s) if s else date.today()


def main():
    lib = Library()
    menu = ("\n1 Add book  2 Add member  3 Issue  4 Return  "
            "5 List books  6 List members  7 Loans  0 Exit\n> ")
    while True:
        choice = input(menu).strip()
        try:
            if choice == "1":
                lib.add_book(Book(input("ISBN: "), input("Title: "), input("Author: ")))
            elif choice == "2":
                cls = KINDS.get(input("Type 1 Student 2 Faculty 3 Guest: ").strip())
                if not cls:
                    raise ValueError("Unknown member type")
                lib.add_member(cls(input("Member ID: "), input("Name: ")))
            elif choice == "3":
                due = lib.issue_book(input("Member ID: "), input("ISBN: "), read_date("Issue date"))
                print(f"Issued. Return by {due}")
            elif choice == "4":
                fine = lib.return_book(input("Member ID: "), input("ISBN: "), read_date("Return date"))
                print(f"Returned. Fine: Rs {fine:.2f}")
            elif choice == "5":
                for b in lib.books.values(): print(b)
            elif choice == "6":
                for m in lib.members.values(): print(m)
            elif choice == "7":
                for l in lib.loans: print(l)
            elif choice == "0":
                break
        except LibraryError as e:
            print("Error:", e)
        except ValueError as e:
            print("Invalid input:", e)
        finally:
            pass


if __name__ == "__main__":
    main()
