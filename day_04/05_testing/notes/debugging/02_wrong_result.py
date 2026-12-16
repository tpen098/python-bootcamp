class Employee:
    def __init__(self, name, leave_days):
        self.name = name
        self.leave_days = leave_days

    def take_leave(self, days):
        if days > self.leave_days:
            raise ValueError(f"Only {self.leave_days} leave days left")

        self.leave_days = days - self.leave_days


ana = Employee("Ana Cruz", 15)
ana.take_leave(3)
print(ana.leave_days)
