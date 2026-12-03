
import pandas as pd
from src.reports import monthly_summary


def test_savings_calculation():

    df = pd.DataFrame([
        {"type": "Income", "amount": 30000},
        {"type": "Expense", "amount": 10000},
        {"type": "Savings", "amount": 5000}
    ])

    result = monthly_summary(df)

    assert result["income"] == 30000
    assert result["expenses"] == 10000
    assert result["savings"] == 5000
    assert result["balance"] == 15000
