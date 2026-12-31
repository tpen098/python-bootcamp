import matplotlib.pyplot as plt
import pandas as pd

sales = pd.read_csv("data/sales.csv")
sales.plot.bar(x="Month", stacked=True, rot=0)
plt.title("Monthly Sales by Channel")
plt.ylabel("Sales (thousand PHP)")
plt.show()
