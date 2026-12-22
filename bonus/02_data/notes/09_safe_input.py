import sqlite3

connection = sqlite3.connect("company.db")
typed = "x' OR 'a' = 'a"

query = "SELECT * FROM employees WHERE employee_id = ?"
print(connection.execute(query, (typed,)).fetchall())

connection.close()
