from openpyxl import Workbook

workbook = Workbook()
print(workbook.sheetnames)

workbook.save("sample.xlsx")
