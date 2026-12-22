from openpyxl import Workbook

leave = [("HR", 12), ("Legal", 8), ("Sales", 15), ("Admin", 5)]

workbook = Workbook()
sheet = workbook.active
sheet.append(["Department", "Days"])

# TODO: Add a row for each department
# TODO: Add a Total row with a SUM formula under the days
# TODO: Save the workbook as leave.xlsx
