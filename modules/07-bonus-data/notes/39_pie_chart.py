import matplotlib.pyplot as plt
import pandas as pd

companies = pd.read_csv("data/companies.csv")
cities = companies["City"].value_counts()
cities.plot.pie(autopct="%.0f%%")
plt.title("Office Locations")
plt.ylabel("")
plt.show()
