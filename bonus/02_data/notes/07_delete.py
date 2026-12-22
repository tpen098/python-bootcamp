import sqlite3

connection = sqlite3.connect("company.db")
connection.execute("DELETE FROM employees WHERE employee_id = ?", ("E003",))
connection.commit()

print(connection.execute("SELECT * FROM employees").fetchall())
connection.close()
