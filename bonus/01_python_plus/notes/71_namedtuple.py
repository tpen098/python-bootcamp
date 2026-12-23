from collections import namedtuple

Employee = namedtuple("Employee", ["employee_id", "name", "leave_days"])
employee = Employee("E001", "Ana Cruz", 15)

print(employee.name)
print(employee[1])
print(employee)
