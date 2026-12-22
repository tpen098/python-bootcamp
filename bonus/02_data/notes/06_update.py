import sqlite3

connection = sqlite3.connect("company.db")
connection.execute(
    "UPDATE employees SET leave_days = ? WHERE employee_id = ?",
    (12, "E001"),
)
connection.commit()

print(connection.execute("SELECT * FROM employees").fetchall())
connection.close()
