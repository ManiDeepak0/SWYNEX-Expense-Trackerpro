from datetime import date
import pytest
from src.validation import validate_transaction

def test_valid_transaction():
    result = validate_transaction("Expense", 250, "Food", "Lunch", date(2026, 12, 1))
    assert result["amount"] == 250.0
    assert result["category"] == "Food"

@pytest.mark.parametrize("amount", [0, -1, "abc"])
def test_invalid_amount(amount):
    with pytest.raises(ValueError):
        validate_transaction("Expense", amount, "Food")

def test_invalid_type():
    with pytest.raises(ValueError):
        validate_transaction("Transfer", 100, "Other")
