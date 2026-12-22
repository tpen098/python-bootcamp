from collections import namedtuple

Employee = namedtuple("Employee", ["employee_id", "name", "leave_days"])
employee = Employee("E001", "Ana Cruz", 15)
updated = employee._replace(leave_days=12)

print(employee.leave_days)
print(updated.leave_days)
employee.leave_days = 12
