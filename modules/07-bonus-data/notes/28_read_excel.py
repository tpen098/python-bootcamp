import pandas as pd

tickets = pd.read_excel("data/tickets.xlsx", sheet_name="Tickets")
print(tickets.head(3))
print(tickets.shape)
