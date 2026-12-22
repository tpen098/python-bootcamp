import sqlite3

staff = [("E002", "Ben Santos", 10), ("E003", "Carla Diaz", 0)]

connection = sqlite3.connect("company.db")
connection.executemany("INSERT INTO employees VALUES (?, ?, ?)", staff)
connection.commit()
connection.close()
