import pandas as pd

tickets = pd.read_csv("data/tickets.csv")
print(tickets.isna().sum())

tickets["Status"] = tickets["Status"].fillna("Unknown")
tickets = tickets.dropna(subset=["Priority"])
print(len(tickets))
