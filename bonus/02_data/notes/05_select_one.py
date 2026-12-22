import sqlite3

connection = sqlite3.connect("company.db")
query = "SELECT name, leave_days FROM employees WHERE employee_id = ?"

print(connection.execute(query, ("E001",)).fetchone())
print(connection.execute(query, ("E999",)).fetchone())

connection.close()
