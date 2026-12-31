from openpyxl import load_workbook

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

sheet["F1"] = "Budget"
sheet["F2"] = 1234567.5
sheet["F2"].number_format = "#,##0.00"
sheet.column_dimensions["F"].width = 16

workbook.save("sample.xlsx")
