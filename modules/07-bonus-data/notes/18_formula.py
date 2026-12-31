from openpyxl import load_workbook

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

sheet["D1"] = "Total"
sheet["D2"] = "=SUM(B2:B5)"
print(sheet["D2"].value)

workbook.save("sample.xlsx")
