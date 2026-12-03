# Expense Tracker Pro

A Python + Streamlit personal finance dashboard to record income and expenses, track monthly budgets, visualize spending, and export transaction reports.

## Features

- Record income and expenses with validation.
- Store transactions and budgets in a local SQLite database.
- Categorize transactions.
- Monthly income, expense, balance and transaction summaries.
- Expense category breakdown chart.
- Monthly budget tracking with 80% warning and over-budget alert.
- Export a selected month's transactions to CSV.
- Delete an individual transaction.
- Automated tests for validation and reporting logic.

## Tech stack

Python 3.10+, Streamlit, SQLite, Pandas, Matplotlib, Pytest.

## Project structure

```text
expense-tracker-pro/
├── app.py
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── reports.py
│   └── validation.py
├── tests/
│   ├── test_reports.py
│   └── test_validation.py
├── data/                 # SQLite database created automatically
├── requirements.txt
├── .gitignore
├── README.md
└── LICENSE
```

## Requirements

- Python 3.10 or newer
- pip

## Installation and setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/expense-tracker-pro.git
cd expense-tracker-pro
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

The SQLite database is created automatically at `data/expense_tracker.db`.

## Run tests

```bash
pytest -q
```

## How to use

1. Add an income or expense using the sidebar.
2. Select a category, amount and transaction date.
3. Set a monthly budget in the sidebar.
4. Select a report month to view totals and charts.
5. Export the selected month's transactions using the CSV button.
6. Delete incorrect transactions from the delete section.

## Validation and error handling

- Rejects unsupported transaction types.
- Rejects non-numeric, zero, negative and excessively large amounts.
- Validates category and description lengths.
- Uses SQLite constraints and parameterized SQL queries.
- Displays actionable validation errors in the interface.

## Data and privacy

Transactions are stored in a local SQLite database on the machine running the app. The app does not require an external account or send financial data to an AI service. Back up the `data/expense_tracker.db` file if you need to preserve your records. Do not commit your database to a public repository.

## GitHub upload

Create an empty GitHub repository named `expense-tracker-pro`, then run:

```bash
git init
git add .
git commit -m "Initial commit: Expense Tracker Pro"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/expense-tracker-pro.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Future enhancements

- User authentication and multiple accounts.
- Recurring transactions and scheduled bills.
- Import transactions from bank CSV files.
- Savings goals and category-specific budgets.
- PDF reports and Excel export.
- Docker deployment and CI pipeline.

## License

MIT
