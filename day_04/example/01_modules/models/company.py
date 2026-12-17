from models.employee import FullTimeEmployee, PartTimeEmployee


class Company:
    def __init__(self):
        self.items = []

    def add(self, employee):
        if self.find(employee.employee_id) is not None:
            raise ValueError("Employee already exists")

        self.items.append(employee)

    def find(self, code):
        for employee in self.items:
            if employee.employee_id == code:
                return employee

        return None

    def remove(self, code):
        employee = self.find(code)

        if employee is None:
            raise ValueError("Employee not found")

        if employee.leave_days > 0:
            raise ValueError("Use or pay out the remaining leave first")

        self.items.remove(employee)


def create_sample_company():
    company = Company()
    company.add(FullTimeEmployee("E001", "Ana Cruz", 15, daily_rate=1500.0))
    company.add(FullTimeEmployee("E002", "Ben Santos", 10))
    company.add(PartTimeEmployee("E003", "Carla Diaz", 0))
    return company
