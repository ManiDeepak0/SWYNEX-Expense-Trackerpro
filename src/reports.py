
import pandas as pd



def monthly_summary(frame):

    if frame.empty:
        return {
            "income": 0.0,
            "expenses": 0.0,
            "savings": 0.0,
            "balance": 0.0,
            "count": 0
        }

    income = frame.loc[
        frame["type"] == "Income", "amount"
    ].sum()

    expenses = frame.loc[
        frame["type"] == "Expense", "amount"
    ].sum()

    savings = frame.loc[
        frame["type"] == "Savings", "amount"
    ].sum()

    remaining = income - expenses - savings

    return {
        "income": float(income),
        "expenses": float(expenses),
        "savings": float(savings),
        "balance": float(remaining),
        "count": len(frame)
    }



def category_summary(frame):

    expenses = frame[
        frame["type"] == "Expense"
    ]

    return (
        expenses.groupby("category", as_index=False)["amount"]
        .sum()
        .rename(columns={"amount": "total"})
        .sort_values("total", ascending=False)
    )


def budget_status(expenses, budget):

    if budget <= 0:
        raise ValueError("Budget must be greater than zero.")

    percentage = (expenses / budget) * 100

    return {
        "percentage": percentage,
        "remaining": max(budget - expenses, 0),
        "overage": max(expenses - budget, 0),
        "over_budget": expenses > budget
    }
