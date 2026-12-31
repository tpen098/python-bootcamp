import pandas as pd

tickets = pd.read_csv("data/tickets.csv")
print(tickets["Department"].unique().tolist())

tickets["Department"] = tickets["Department"].str.strip().str.upper()
print(tickets["Department"].unique().tolist())
