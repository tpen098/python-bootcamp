class Employee:
    def __init__(self, employee_id, name, leave_days=0):
        self.employee_id = employee_id
        self.name = name
        self.leave_days = leave_days

    def add_leave(self, days):
        self.leave_days += days

    def take_leave(self, days):
        self.leave_days -= days

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def calculate_pay(self, days):
        raise NotImplementedError()

    def __str__(self):
        return f"{self.employee_id} {self.name} ({self.leave_days} days)"


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, leave_days=0, daily_rate=1200.0):
        super().__init__(employee_id, name, leave_days)
        self.daily_rate = daily_rate

    def calculate_pay(self, days):
        return self.daily_rate * days


class PartTimeEmployee(Employee):
    def calculate_pay(self, days):
        return 600 * days


employees = [
    FullTimeEmployee("E001", "Ana Cruz", 15, daily_rate=1500.0),
    FullTimeEmployee("E002", "Ben Santos", 10),
    PartTimeEmployee("E003", "Carla Diaz"),
]

for employee in employees:
    print(employee, employee.calculate_pay(2))
