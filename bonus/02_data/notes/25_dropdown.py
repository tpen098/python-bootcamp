from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

choices = DataValidation(type="list", formula1='"HR,Legal,Sales,Admin"')
choices.add("A2:A100")
sheet.add_data_validation(choices)

workbook.save("sample.xlsx")
