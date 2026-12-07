"""Custom exceptions for the library system."""

class LibraryError(Exception):
    """Base class for all library errors."""

class BookNotFoundError(LibraryError):
    pass

class MemberNotFoundError(LibraryError):
    pass

class BookUnavailableError(LibraryError):
    pass

class BorrowLimitExceededError(LibraryError):
    pass

class InvalidReturnError(LibraryError):
    pass
