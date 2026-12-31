from openpyxl import load_workbook

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

total = 0
for department, count in sheet.iter_rows(min_row=2, values_only=True):
    total += count

print(total)
