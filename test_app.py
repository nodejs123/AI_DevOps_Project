import pytest
from ai_engine import validate_review


def test_valid_review():
    assert validate_review("Excellent product") == "Excellent product"


def test_empty_review():
    with pytest.raises(ValueError):
        validate_review("")


def test_spaces_review():
    with pytest.raises(ValueError):
        validate_review("     ")


def test_invalid_review():
    with pytest.raises(ValueError):
        validate_review(123)


def test_review_with_spaces():
    assert validate_review("  Good product  ") == "Good product"
