import pandas as pd

tickets = pd.read_csv("data/tickets.csv")
longest = tickets.sort_values("Hours", ascending=False)

print(longest[["Ticket", "Hours"]].head(3))
