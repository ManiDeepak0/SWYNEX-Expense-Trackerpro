
from datetime import date

ALLOWED_TYPES = {
    "Income",
    "Expense",
    "Savings"
}


def validate_transaction(
    kind,
    amount,
    category,
    description="",
    txn_date=None
):

    if kind not in ALLOWED_TYPES:
        raise ValueError("Invalid transaction type.")

    try:
        amount = float(amount)
    except (TypeError, ValueError) as exc:
        raise ValueError("Amount must be a valid number.") from exc

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if amount > 100_000_000:
        raise ValueError("Amount exceeds the supported limit.")

    category = str(category).strip()

    if not category or len(category) > 40:
        raise ValueError("Category must contain 1-40 characters.")

    description = str(description or "").strip()

    if len(description) > 120:
        raise ValueError("Description cannot exceed 120 characters.")

    txn_date = txn_date or date.today()

    if not isinstance(txn_date, date):
        raise ValueError("Invalid transaction date.")

    return {
        "type": kind,
        "amount": amount,
        "category": category,
        "description": description,
        "date": txn_date
    }
