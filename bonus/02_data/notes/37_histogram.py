import matplotlib.pyplot as plt
import pandas as pd

companies = pd.read_csv("data/companies.csv")
revenue = companies["Revenue"]
revenue.plot.hist(bins=6, edgecolor="white")
plt.title("Companies by Revenue")
plt.xlabel("Revenue (million PHP)")
plt.show()
