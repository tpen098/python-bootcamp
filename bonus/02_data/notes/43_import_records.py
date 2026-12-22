import sqlite3

import pandas as pd

tickets = pd.read_csv("data/tickets.csv")

connection = sqlite3.connect("tickets.db")
tickets.to_sql("tickets", connection, if_exists="replace", index=False)

print(connection.execute("SELECT COUNT(*) FROM tickets").fetchone())
connection.close()
