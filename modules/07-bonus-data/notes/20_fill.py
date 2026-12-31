from openpyxl import load_workbook
from openpyxl.styles import PatternFill

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

for cell in sheet[1]:
    cell.fill = PatternFill(fill_type="solid", fgColor="345A91")

workbook.save("sample.xlsx")
