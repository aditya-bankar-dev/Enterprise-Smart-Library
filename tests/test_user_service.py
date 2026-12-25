import pytest
from app.services.library_service import LibraryService


def test_add_user_success():
    user = LibraryService.add_user(
        "U103", "John Doe", "Student"
    )

    assert user["user_id"] == "U103"
    assert user["name"] == "John Doe"


def test_add_duplicate_user():
    with pytest.raises(ValueError):
        LibraryService.add_user(
            "U101", "Another User", "Student"
        )


def test_delete_user_with_active_loans():
    LibraryService.borrow_book("U101", "B001")

    with pytest.raises(ValueError):
        LibraryService.delete_user("U101")
