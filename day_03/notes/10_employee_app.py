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

    def __str__(self):
        return f"{self.employee_id} {self.name} ({self.leave_days} days)"


ana = Employee("E001", "Ana Cruz", 15)
ben = Employee("E002", "Ben Santos", 10)

ana.take_leave(3)
ana.add_leave(5)
ana.rename("Ana R. Cruz")

print(ana)
print(ben)
