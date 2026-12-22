import pandas as pd

tickets = pd.read_csv("data/tickets.csv")
urgent = tickets[tickets["Priority"] == "High"]
slow = tickets[(tickets["Priority"] == "High") & (tickets["Hours"] > 5)]

print(urgent["Ticket"].tolist())
print(slow["Ticket"].tolist())
