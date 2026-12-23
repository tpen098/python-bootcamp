import pandas as pd

tickets = pd.read_csv("data/tickets.csv")

print(tickets["Hours"].sum())
print(tickets["Hours"].mean())
print(tickets["Priority"].value_counts())
