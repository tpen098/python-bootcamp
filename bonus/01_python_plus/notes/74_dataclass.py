from dataclasses import dataclass


@dataclass
class Employee:
    employee_id: str
    name: str
    leave_days: int = 0


employee = Employee("E001", "Ana Cruz")
print(employee)
print(employee == Employee("E001", "Ana Cruz"))
