import pandas as pd

tickets = pd.read_csv("data/tickets.csv")
tickets["Cost"] = tickets["Hours"] * 250

print(tickets[["Department", "Hours", "Cost"]].head(3))
