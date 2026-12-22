"""The company that keeps every employee."""

from models.employee import Employee, FullTimeEmployee, PartTimeEmployee


class Company:
    """Keeps employees by ID and checks the rules for adding and removing them."""

    def __init__(self) -> None:
        self.items = []

    def add(self, employee: Employee) -> None:
        """Add an employee, or raise ValueError if the ID is taken."""
        if self.find(employee.employee_id) is not None:
            raise ValueError("Employee already exists")

        self.items.append(employee)

    def find(self, employee_id: str) -> Employee | None:
        """Return the employee with this ID, or None."""
        for employee in self.items:
            if employee.employee_id == employee_id:
                return employee

        return None

    def remove(self, employee_id: str) -> None:
        """Remove an employee who has no leave left."""
        employee = self.find(employee_id)

        if employee is None:
            raise ValueError("Employee not found")

        if employee.leave_days > 0:
            raise ValueError("Use or pay out the remaining leave first")

        self.items.remove(employee)


def create_sample_company() -> Company:
    company = Company()
    company.add(FullTimeEmployee("E001", "Ana Cruz", 15, daily_rate=1500))
    company.add(FullTimeEmployee("E002", "Ben Santos", 10))
    company.add(PartTimeEmployee("E003", "Carla Diaz"))
    return company
