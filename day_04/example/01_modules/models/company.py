class Company:
    def __init__(self):
        self.items = []

    def add(self, employee):
        if self.find(employee.employee_id) is not None:
            raise ValueError("Employee already exists")

        self.items.append(employee)

    def find(self, employee_id):
        for employee in self.items:
            if employee.employee_id == employee_id:
                return employee

        return None

    def remove(self, employee_id):
        employee = self.find(employee_id)

        if employee is None:
            raise ValueError("Employee not found")

        if employee.leave_days > 0:
            raise ValueError("Use or pay out the remaining leave first")

        self.items.remove(employee)
