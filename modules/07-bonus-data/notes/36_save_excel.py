import pandas as pd

companies = pd.read_csv("data/companies.csv")
top = companies[companies["Revenue"] > 50]

with pd.ExcelWriter("report.xlsx") as writer:
    companies.to_excel(writer, sheet_name="All", index=False)
    top.to_excel(writer, sheet_name="Top", index=False)

print(len(companies), len(top))
