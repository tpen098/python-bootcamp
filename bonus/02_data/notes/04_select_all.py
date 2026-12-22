import sqlite3

connection = sqlite3.connect("company.db")
rows = connection.execute("SELECT * FROM employees")

for row in rows:
    print(row)

connection.close()
