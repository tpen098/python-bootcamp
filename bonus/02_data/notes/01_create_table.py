import sqlite3

connection = sqlite3.connect("company.db")
connection.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        employee_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        leave_days INTEGER NOT NULL
    )
""")
connection.close()
