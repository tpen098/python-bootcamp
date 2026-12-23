from openpyxl import load_workbook

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

tickets = {"HR": 30, "Legal": 23, "Sales": 34, "Admin": 13}
for department, count in tickets.items():
    sheet.append([department, count])

print(sheet.max_row, sheet.max_column)
workbook.save("sample.xlsx")
