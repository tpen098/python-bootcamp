import sqlite3

connection = sqlite3.connect("company.db")
connection.execute(
    "INSERT INTO employees VALUES (?, ?, ?)",
    ("E001", "Ana Cruz", 15),
)
connection.commit()
connection.close()
