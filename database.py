
import sqlite3
import os

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

# Database file location
DB_NAME = "data/expenses.db"

# Connect Python to SQLite database
def connect_db():
    return sqlite3.connect(DB_NAME)


# Create expenses table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT
        )
    """)

    conn.commit()
    conn.close()


# Add a new expense
def add_expense(amount, category, date, description):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (amount, category, date, description)
        VALUES (?, ?, ?, ?)
    """, (amount, category, date, description))

    conn.commit()
    conn.close()


# Get all expenses
def get_expenses():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses ORDER BY date DESC, id DESC")

    expenses = cursor.fetchall()

    conn.close()

    return expenses



# Delete an expense
def delete_expense(expense_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

