from openpyxl import Workbook

workbook = Workbook()
sheet = workbook.active
sheet.title = "Tickets"
sheet.append(["Ticket", "Status"])

# TODO: Lock the sheet, but leave A2:B50 open for editing
# TODO: Allow only New, Ongoing, or Done in B2:B50
# TODO: Save the workbook as template.xlsx
