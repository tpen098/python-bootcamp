class Employee:
    def __init__(self, employee_id, name, leave_days=0):
        self.employee_id = employee_id
        self.name = name
        self.leave_days = leave_days

    def add_leave(self, days):
        self.leave_days += days

    def take_leave(self, days):
        self.leave_days -= days


ana = Employee("E001", "Ana Cruz", 15)
ben = Employee("E002", "Ben Santos", 10)

ana.take_leave(3)
ana.add_leave(5)

print(ana.employee_id, ana.name, ana.leave_days)
print(ben.employee_id, ben.name, ben.leave_days)
