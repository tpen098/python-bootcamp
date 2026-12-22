from openpyxl import load_workbook

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

sheet["A1"] = "Department"
sheet.cell(row=1, column=2).value = "Open"

print(sheet["A1"].value)
print(sheet["B1"].value)

workbook.save("sample.xlsx")
