# Library Management System

A simple, modular Python library management system demonstrating OOP, runtime polymorphism, custom exception handling, and JSON file persistence.

## Features

- **Book Issuing & Deadlines**: Return deadlines depend on member type (`StudentMember`: 14 days, `FacultyMember`: 60 days, `GuestMember`: 7 days).
- **Book Returns & Fines**: Overdue fines via runtime polymorphism (Rs 2/day students, Rs 1/day faculty, Rs 10/day guests).
- **Borrow Limits**: Students 3, faculty 10, guests 1.
- **Exception Handling**: Custom exceptions in `exceptions.py`.
- **File Handling**: Data saved to `library_data.json`, transactions logged to `transactions.log`.

## Files

| File | Purpose |
|------|---------|
| `models.py` | Book and member classes (polymorphism) |
| `library.py` | Core logic: issue, return, deadlines |
| `exceptions.py` | Custom exceptions |
| `storage.py` | JSON load/save and logging |
| `main.py` | Menu-driven program |

## Run

```bash
python main.py
```
