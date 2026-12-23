import matplotlib.pyplot as plt
import pandas as pd

sales = pd.read_csv("data/sales.csv")
sales.plot.line(x="Month", marker="o")
plt.title("Monthly Sales")
plt.ylabel("Sales (thousand PHP)")
plt.show()
