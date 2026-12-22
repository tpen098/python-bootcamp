class Employee:
    def __init__(self, employee_id, name, leave_days=0):
        self.employee_id = employee_id
        self.name = name
        self.leave_days = leave_days

    def __eq__(self, other):
        return (
            self.employee_id == other.employee_id
            and self.name == other.name
            and self.leave_days == other.leave_days
        )


print(Employee("E001", "Ana Cruz") == Employee("E001", "Ana Cruz"))
