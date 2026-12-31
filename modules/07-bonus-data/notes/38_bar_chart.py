import matplotlib.pyplot as plt
import pandas as pd

companies = pd.read_csv("data/companies.csv")
sectors = companies["Sector"].value_counts()
sectors.plot.bar(rot=0)
plt.title("Companies per Sector")
plt.ylabel("Companies")
plt.show()
