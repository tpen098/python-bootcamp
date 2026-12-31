from dataclasses import dataclass


@dataclass
class Employee:
    name: str
    leave_days: int = 15


ana = Employee("Ana Cruz")
ben = Employee("Ben Santos", 20)
print(ana)
print(ben)
print(ana == Employee("Ana Cruz"))
