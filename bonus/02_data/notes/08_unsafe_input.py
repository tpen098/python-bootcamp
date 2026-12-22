import sqlite3

connection = sqlite3.connect("company.db")
typed = "x' OR 'a' = 'a"

query = f"SELECT * FROM employees WHERE employee_id = '{typed}'"
print(query)
print(connection.execute(query).fetchall())

connection.close()
