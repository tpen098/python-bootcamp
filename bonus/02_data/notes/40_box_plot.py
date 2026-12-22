import matplotlib.pyplot as plt
import pandas as pd

companies = pd.read_csv("data/companies.csv")
companies.boxplot(column="Revenue", by="Sector")
plt.suptitle("")
plt.title("Revenue by Sector")
plt.ylabel("Revenue (million PHP)")
plt.show()
