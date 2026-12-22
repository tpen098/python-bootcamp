from openpyxl import load_workbook
from openpyxl.styles import Alignment

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]
sheet.column_dimensions["A"].width = 20

for cell in sheet[1]:
    cell.alignment = Alignment(horizontal="center", vertical="center")

workbook.save("sample.xlsx")
