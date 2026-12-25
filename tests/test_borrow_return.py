import pytest
from app.services.library_service import LibraryService


def test_borrow_and_return_book():
    loan = LibraryService.borrow_book("U101", "B001")

    assert loan["status"] == "BORROWED"

    returned_loan = LibraryService.return_book(
        loan["loan_id"]
    )

    assert returned_loan["status"] == "RETURNED"


def test_student_borrowing_limit():
    LibraryService.borrow_book("U101", "B001")
    LibraryService.borrow_book("U101", "B001")
    LibraryService.borrow_book("U101", "B001")

    with pytest.raises(ValueError):
        LibraryService.borrow_book("U101", "B002")
