import pandas as pd

companies = pd.read_csv("data/companies.csv")

print(companies.groupby("Sector")["Revenue"].mean())
print(companies.groupby("Sector")["Employees"].sum())
