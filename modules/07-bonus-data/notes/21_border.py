from openpyxl import load_workbook
from openpyxl.styles import Border, Side

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]
line = Side(style="thin", color="000000")

for row in sheet["A1:B5"]:
    for cell in row:
        cell.border = Border(left=line, right=line, top=line, bottom=line)

workbook.save("sample.xlsx")
