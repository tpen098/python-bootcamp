class Employee:
    def __init__(self, leave_days):
        self.leave_days = leave_days

    def take_leave(self, days):
        if days > self.leave_days:
            raise ValueError("Not enough leave")
        self.leave_days = days - self.leave_days


ana = Employee(15)
ana.take_leave(3)
print(ana.leave_days)
