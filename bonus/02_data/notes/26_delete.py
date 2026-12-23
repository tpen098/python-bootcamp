from openpyxl import load_workbook

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

sheet["F1"] = None
sheet["F2"] = None
sheet.delete_rows(5)
del workbook["Sheet"]

print(sheet.max_row, workbook.sheetnames)
workbook.save("sample.xlsx")
