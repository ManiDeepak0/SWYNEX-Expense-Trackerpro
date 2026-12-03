
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

from src.database import (
    init_db,
    add_transaction,
    get_transactions,
    delete_transaction,
    set_budget,
    get_budget,
    set_savings_goal,
    get_savings_goal,
)
from src.validation import validate_transaction
from src.reports import (
    monthly_summary,
    category_summary,
    budget_status,
)

st.set_page_config(
    page_title="Expense Tracker Pro",
    page_icon="💰",
    layout="wide"
)

init_db()

st.title("💰 Expense Tracker Pro")
st.caption(
    "Manage income, expenses, savings and emergency funds "
    "in one place."
)

# ---------------- TRANSACTION CATEGORIES ----------------

CATEGORIES = {
    "Expense": [
        "Food", "Transport", "Shopping", "Bills",
        "Health", "Education", "Family Emergency",
        "Medical Emergency", "Entertainment", "Other"
    ],
    "Income": [
        "Salary", "Freelance", "Business",
        "Investment", "Gift", "Other"
    ],
    "Savings": [
        "General Savings", "Emergency Fund",
        "Family Emergency Fund",
        "Medical Emergency Fund",
        "Other Savings"
    ]
}

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.header("➕ Add Transaction")

    kind = st.selectbox(
        "Transaction Type",
        ["Expense", "Income", "Savings"]
    )

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0,
        step=100.0,
        format="%.2f"
    )

    category = st.selectbox(
        "Category",
        CATEGORIES[kind]
    )

    txn_date = st.date_input(
        "Date",
        value=date.today()
    )

    description = st.text_input(
        "Description",
        max_chars=120
    )

    if st.button(
        "Add Transaction",
        type="primary",
        use_container_width=True
    ):
        try:
            data = validate_transaction(
                kind,
                amount,
                category,
                description,
                txn_date
            )

            add_transaction(**data)

            st.success("Transaction added successfully!")
            st.rerun()

        except ValueError as exc:
            st.error(str(exc))

    st.divider()

    # MONTHLY EXPENSE BUDGET

    st.header("📊 Monthly Budget")

    budget_month = st.date_input(
        "Budget Month",
        value=date.today(),
        key="budget_month"
    )

    budget_amount = st.number_input(
        "Expense Budget (₹)",
        min_value=0.0,
        step=500.0
    )

    if st.button("Save Expense Budget", use_container_width=True):

        if budget_amount <= 0:
            st.error("Budget must be greater than zero.")
        else:
            set_budget(
                budget_month.strftime("%Y-%m"),
                budget_amount
            )
            st.success("Expense budget saved!")
            st.rerun()

    st.divider()

    # MONTHLY SAVINGS GOAL

    st.header("🎯 Monthly Savings Goal")

    savings_month = st.date_input(
        "Savings Goal Month",
        value=date.today(),
        key="savings_month"
    )

    savings_goal = st.number_input(
        "Savings Target (₹)",
        min_value=0.0,
        step=500.0
    )

    if st.button("Save Savings Goal", use_container_width=True):

        if savings_goal <= 0:
            st.error("Savings goal must be greater than zero.")
        else:
            set_savings_goal(
                savings_month.strftime("%Y-%m"),
                savings_goal
            )
            st.success("Savings goal saved!")
            st.rerun()


# ---------------- FETCH TRANSACTIONS ----------------

transactions = get_transactions()

if transactions.empty:
    st.info(
        "No transactions yet. Add your first transaction "
        "using the sidebar."
    )
    st.stop()

transactions["date"] = pd.to_datetime(
    transactions["date"]
).dt.date

current_month = date.today().strftime("%Y-%m")

months = sorted(
    set(
        d.strftime("%Y-%m")
        for d in transactions["date"]
    ) | {current_month},
    reverse=True
)

selected_month = st.selectbox(
    "Select Report Month",
    months
)

month_df = transactions[
    transactions["date"].apply(
        lambda d: d.strftime("%Y-%m") == selected_month
    )
].copy()

summary = monthly_summary(month_df)


# ---------------- MAIN FINANCIAL DASHBOARD ----------------

st.header("📈 Financial Overview")


c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Income",
    f"₹{summary['income']:,.2f}"
)

c2.metric(
    "Total Expenses",
    f"₹{summary['expenses']:,.2f}"
)

c3.metric(
    "Total Savings",
    f"₹{summary['savings']:,.2f}"
)

c4.metric(
    "Remaining Balance",
    f"₹{summary['balance']:,.2f}"
)


st.caption(
    "Available balance = Income − Expenses − Savings "
    "for the selected month."
)


# ---------------- EXPENSE BUDGET TRACKER ----------------


# ---------------- EXPENSE & SAVINGS BUDGET TRACKER ----------------

st.divider()
st.header("📊 Monthly Budget & Fund Tracker")

budget = get_budget(selected_month)

if budget:

    # Monthly expense calculations
    total_expenses = summary["expenses"]
    total_savings = summary["savings"]

    # Savings breakdown for selected month
    monthly_savings = month_df[
        month_df["type"] == "Savings"
    ]

    family_fund = monthly_savings.loc[
        monthly_savings["category"] == "Family Emergency Fund",
        "amount"
    ].sum()

    medical_fund = monthly_savings.loc[
        monthly_savings["category"] == "Medical Emergency Fund",
        "amount"
    ].sum()

    general_savings = total_savings - family_fund - medical_fund

    # Overall allocation
    total_allocated = total_expenses + total_savings

    remaining_budget = budget - total_allocated

    percentage = (total_allocated / budget) * 100

    st.subheader("Monthly Financial Allocation")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Expense Budget",
        f"₹{budget:,.2f}"
    )

    c2.metric(
        "Total Expenses",
        f"₹{total_expenses:,.2f}"
    )

    c3.metric(
        "Total Savings",
        f"₹{total_savings:,.2f}"
    )

    st.subheader("Savings Breakdown")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "General Savings",
        f"₹{general_savings:,.2f}"
    )

    c2.metric(
        "Family Emergency Fund",
        f"₹{family_fund:,.2f}"
    )

    c3.metric(
        "Medical Emergency Fund",
        f"₹{medical_fund:,.2f}"
    )

    st.subheader("Total Budget Utilization")

    st.progress(
        min(max(percentage / 100, 0), 1)
    )

    st.write(
        f"Allocated: ₹{total_allocated:,.2f} "
        f"out of ₹{budget:,.2f} "
        f"({percentage:.1f}%)"
    )

    if remaining_budget < 0:

        st.error(
            f"Budget exceeded by ₹{abs(remaining_budget):,.2f}"
        )

    elif percentage >= 80:

        st.warning(
            f"Only ₹{remaining_budget:,.2f} remains in your budget."
        )

    else:

        st.success(
            f"₹{remaining_budget:,.2f} remaining."
        )

else:

    st.info(
        "Please configure your monthly budget in the sidebar."
    )

# ---------------- SAVINGS GOAL TRACKER ----------------

st.divider()
st.header("🎯 Monthly Savings Goal")

goal = get_savings_goal(selected_month)

if goal:

    saved = summary["savings"]

    percentage = (saved / goal) * 100

    st.progress(
        min(percentage / 100, 1.0)
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Savings Target",
        f"₹{goal:,.2f}"
    )

    col2.metric(
        "Amount Saved",
        f"₹{saved:,.2f}"
    )

    col3.metric(
        "Remaining Target",
        f"₹{max(goal - saved, 0):,.2f}"
    )

    if saved >= goal:
        st.success("Congratulations! Your savings goal is achieved.")
    else:
        st.info(f"You have completed {percentage:.1f}% of your savings goal.")

else:
    st.info("Set a monthly savings goal using the sidebar.")


# ---------------- EMERGENCY FUNDS ----------------

st.divider()
st.header("🚨 Emergency Fund Tracker")

all_savings = transactions[
    transactions["type"] == "Savings"
]

family_fund = all_savings.loc[
    all_savings["category"] == "Family Emergency Fund",
    "amount"
].sum()

medical_fund = all_savings.loc[
    all_savings["category"] == "Medical Emergency Fund",
    "amount"
].sum()

general_fund = all_savings.loc[
    all_savings["category"].isin(
        ["General Savings", "Emergency Fund", "Other Savings"]
    ),
    "amount"
].sum()

col1, col2, col3 = st.columns(3)

col1.metric(
    "👨‍👩‍👧 Family Emergency Fund",
    f"₹{family_fund:,.2f}"
)

col2.metric(
    "🏥 Medical Emergency Fund",
    f"₹{medical_fund:,.2f}"
)

col3.metric(
    "💰 General Savings",
    f"₹{general_fund:,.2f}"
)

st.caption(
    "Emergency fund totals represent all recorded savings "
    "contributions, across all dates."
)


# ---------------- CHARTS ----------------

st.divider()
st.header("📉 Financial Analytics")

left, right = st.columns(2)

with left:

    st.subheader("Income, Expenses and Savings")

    fig, ax = plt.subplots()

    ax.bar(
        ["Income", "Expenses", "Savings"],
        [
            summary["income"],
            summary["expenses"],
            summary["savings"]
        ]
    )

    ax.set_ylabel("Amount (₹)")
    ax.set_title(selected_month)

    st.pyplot(fig)
    plt.close(fig)


with right:

    st.subheader("Expense Categories")

    cats = category_summary(month_df)

    if not cats.empty:

        fig, ax = plt.subplots()

        ax.pie(
            cats["total"],
            labels=cats["category"],
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Expense Breakdown")

        st.pyplot(fig)
        plt.close(fig)

    else:
        st.caption("No expenses recorded this month.")


# ---------------- TRANSACTION HISTORY ----------------

st.divider()
st.header("📋 Transaction History")

display_df = month_df.sort_values(
    "date",
    ascending=False
)

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

csv = display_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    "⬇️ Export Monthly Report to CSV",
    csv,
    f"expense-report-{selected_month}.csv",
    "text/csv"
)


# ---------------- DELETE TRANSACTION ----------------

with st.expander("🗑️ Delete a Transaction"):

    options = {
        f"#{row.id} · {row.date} · {row.type} · "
        f"₹{row.amount:.2f} · {row.category}": int(row.id)
        for row in display_df.itertuples()
    }

    if options:

        selected = st.selectbox(
            "Select transaction",
            list(options)
        )

        if st.button("Delete Selected Transaction"):

            delete_transaction(options[selected])

            st.success("Transaction deleted.")
            st.rerun()
