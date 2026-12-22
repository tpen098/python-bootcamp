from openpyxl import load_workbook

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

for department, count in sheet.iter_rows(values_only=True):
    print(department, count)
