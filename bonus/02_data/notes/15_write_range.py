from openpyxl import load_workbook

workbook = load_workbook("sample.xlsx")
sheet = workbook["Tickets"]

counts = [31, 20, 40, 15]
for count, (cell,) in zip(counts, sheet["B2:B5"]):
    cell.value = count

print(sheet["B2"].value)
workbook.save("sample.xlsx")
