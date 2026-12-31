from openpyxl import Workbook

workbook = Workbook()
sheet = workbook["Sheet"]
sheet["A1"] = "Hello"

workbook.create_sheet("Tickets")
print(workbook.sheetnames)

workbook.save("sample.xlsx")
