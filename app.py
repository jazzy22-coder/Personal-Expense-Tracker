
import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    create_table,
    add_expense,
    get_expenses,
    delete_expense
)

from analysis import (
    calculate_total,
    calculate_monthly_total,
    category_summary
)

from datetime import date, datetime

# Page configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Create database table
create_table()

# Dashboard heading
st.title("💰 Personal Expense Tracker")
st.write("Track your daily expenses and manage your money easily!")

st.divider()

# Sidebar
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Choose an option",
    ["Dashboard", "Add Expense", "View Expenses", "Delete Expense"]
)

# Dashboard
if menu == "Dashboard":

    st.header("📊 Expense Dashboard")

    total = calculate_total()

    current_month = datetime.today().strftime("%Y-%m")

    monthly_total = calculate_monthly_total(current_month)

    col1, col2 = st.columns(2)

    col1.metric("Total Expenses", f"₹{total:,.2f}")

    col2.metric("This Month", f"₹{monthly_total:,.2f}")

    expenses = get_expenses()

    if expenses:

        df = pd.DataFrame(
            expenses,
            columns=[
                "ID",
                "Amount",
                "Category",
                "Date",
                "Description"
            ]
        )

        st.subheader("Category-wise Spending")

        summary = category_summary()

        if summary:
            fig = px.pie(
                names=list(summary.keys()),
                values=list(summary.values()),
                title="Expenses by Category"
            )

            st.plotly_chart(fig, use_container_width=True)

        st.subheader("Recent Expenses")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No expenses added yet. Start by adding your first expense!")

# Add Expense
elif menu == "Add Expense":

    st.header("➕ Add New Expense")

    with st.form("expense_form"):

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.01,
            step=10.0
        )

        category = st.selectbox(
            "Category",
            ["Food", "Travel", "Shopping", "Bills",
             "Entertainment", "Health", "Education", "Other"]
        )

        expense_date = st.date_input(
            "Expense Date",
            value=date.today()
        )

        description = st.text_input(
            "Description",
            placeholder="Example: Lunch, Bus ticket..."
        )

        submitted = st.form_submit_button("Save Expense")

        if submitted:

            add_expense(
                amount,
                category,
                expense_date.strftime("%Y-%m-%d"),
                description
            )

            st.success("Expense added successfully! 🎉")
            st.rerun()

# View Expenses
elif menu == "View Expenses":

    st.header("📋 All Expenses")

    expenses = get_expenses()

    if expenses:

        df = pd.DataFrame(
            expenses,
            columns=[
                "ID",
                "Amount",
                "Category",
                "Date",
                "Description"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Total Spending")

        st.metric(
            "Total",
            f"₹{calculate_total():,.2f}"
        )

    else:
        st.info("No expenses available yet.")

# Delete Expense
elif menu == "Delete Expense":

    st.header("🗑️ Delete an Expense")

    expenses = get_expenses()

    if expenses:

        expense_ids = [expense[0] for expense in expenses]

        selected_id = st.selectbox(
            "Select Expense ID",
            expense_ids
        )

        if st.button("Delete Selected Expense"):

            delete_expense(selected_id)

            st.success("Expense deleted successfully!")

            st.rerun()

    else:
        st.info("No expenses available to delete.")

