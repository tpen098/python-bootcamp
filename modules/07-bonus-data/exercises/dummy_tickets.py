from datetime import datetime, timedelta
from random import choice, randint, seed

seed(123)

HEADERS = ["Department", "Priority", "Status", "Start", "End"]

# TODO: Import Workbook
# TODO: Add the headers and 10,000 random tickets to a sheet named Tickets
# TODO: Save the workbook as many_tickets.xlsx

# One random ticket
department = choice(["HR", "Legal", "sales ", "Tech"])
priority = choice(["Low", "Medium", "High", None])
status = choice(["New", "Ongoing", "Done", None])
start = datetime(2026, 5, 1) + timedelta(hours=randint(0, 2000))
end = start + timedelta(hours=randint(1, 200))
print(department, priority, status, start, end)
