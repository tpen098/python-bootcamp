from openpyxl import load_workbook
from openpyxl.styles import Font

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

for cell in sheet[1]:
    cell.font = Font(name="Calibri", bold=True, color="FFFFFF")

workbook.save("sample.xlsx")
