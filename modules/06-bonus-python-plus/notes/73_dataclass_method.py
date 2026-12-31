from dataclasses import dataclass, field


@dataclass
class Employee:
    name: str
    leave_days: int = 0
    history: list[str] = field(default_factory=list)

    def take_leave(self, days):
        self.leave_days -= days
        self.history.append(f"Took {days} days")


employee = Employee("Ana Cruz", 15)
employee.take_leave(3)
print(employee)
