import sqlite3

import pandas as pd

connection = sqlite3.connect("tickets.db")
query = "SELECT Ticket, Hours FROM tickets WHERE Priority = ?"
urgent = pd.read_sql_query(query, connection, params=("High",))
connection.close()

urgent.to_excel("urgent_tickets.xlsx", index=False)
print(urgent)
