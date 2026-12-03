
import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "expense_tracker.db"
)


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


def init_db():

    with get_connection() as conn:

        table = conn.execute(
            "SELECT sql FROM sqlite_master "
            "WHERE type='table' AND name='transactions'"
        ).fetchone()

        if table and "'Savings'" not in table["sql"]:
            conn.execute(
                "ALTER TABLE transactions RENAME TO transactions_old"
            )

            conn.execute("""
                CREATE TABLE transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT NOT NULL
                        CHECK(type IN ('Income', 'Expense', 'Savings')),
                    amount REAL NOT NULL CHECK(amount > 0),
                    category TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    date TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)

            conn.execute("""
                INSERT INTO transactions
                    (id, type, amount, category, description, date, created_at)
                SELECT
                    id, type, amount, category, description, date, created_at
                FROM transactions_old
            """)

            conn.execute("DROP TABLE transactions_old")

        else:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT NOT NULL
                        CHECK(type IN ('Income', 'Expense', 'Savings')),
                    amount REAL NOT NULL CHECK(amount > 0),
                    category TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    date TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                month TEXT PRIMARY KEY,
                amount REAL NOT NULL CHECK(amount > 0)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS savings_goals (
                month TEXT PRIMARY KEY,
                amount REAL NOT NULL CHECK(amount > 0)
            )
        """)


def add_transaction(type, amount, category, description, date):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO transactions
                (type, amount, category, description, date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            type,
            float(amount),
            category,
            description,
            date.isoformat()
        ))


def get_transactions():

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT id, type, amount, category, description, date
            FROM transactions
            ORDER BY date DESC, id DESC
        """).fetchall()

    return pd.DataFrame(
        [dict(row) for row in rows],
        columns=[
            "id", "type", "amount",
            "category", "description", "date"
        ]
    )


def delete_transaction(transaction_id):

    with get_connection() as conn:

        conn.execute(
            "DELETE FROM transactions WHERE id = ?",
            (int(transaction_id),)
        )


def set_budget(month, amount):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO budgets (month, amount)
            VALUES (?, ?)
            ON CONFLICT(month)
            DO UPDATE SET amount = excluded.amount
        """, (month, float(amount)))


def get_budget(month):

    with get_connection() as conn:

        row = conn.execute(
            "SELECT amount FROM budgets WHERE month = ?",
            (month,)
        ).fetchone()

    return float(row["amount"]) if row else None


# ---------------- SAVINGS GOALS ----------------

def set_savings_goal(month, amount):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO savings_goals (month, amount)
            VALUES (?, ?)
            ON CONFLICT(month)
            DO UPDATE SET amount = excluded.amount
        """, (month, float(amount)))


def get_savings_goal(month):

    with get_connection() as conn:

        row = conn.execute(
            "SELECT amount FROM savings_goals WHERE month = ?",
            (month,)
        ).fetchone()

    return float(row["amount"]) if row else None
