from abc import ABC, abstractmethod


class InsufficientLeaveError(ValueError):
    pass


class Employee(ABC):
    def __init__(self, employee_id, name, leave_days=0):
        if not employee_id.isalnum():
            raise ValueError("Employee ID must use only letters and digits")
        if leave_days < 0:
            raise ValueError("Leave days cannot be negative")

        self.employee_id = employee_id
        self.name = ""
        self.rename(name)
        self._leave_days = leave_days

    @property
    def leave_days(self):
        return self._leave_days

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def add_leave(self, days):
        if days <= 0:
            raise ValueError("Days must be positive")

        self._leave_days += days

    def take_leave(self, days):
        if days <= 0:
            raise ValueError("Days must be positive")

        if days > self._leave_days:
            raise InsufficientLeaveError(f"Only {self._leave_days} leave days left")

        self._leave_days -= days

    @abstractmethod
    def calculate_pay(self, days):
        pass

    def __str__(self):
        return f"{self.employee_id} {self.name} ({self._leave_days} days)"


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, leave_days=0, daily_rate=1200.0):
        super().__init__(employee_id, name, leave_days)
        self.daily_rate = daily_rate

    def calculate_pay(self, days):
        return self.daily_rate * days


class PartTimeEmployee(Employee):
    def calculate_pay(self, days):
        return 600 * days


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


company = create_sample_company()
company.find("E001").take_leave(3)
company.remove("E003")

try:
    company.add(PartTimeEmployee("E001", "Ana Copy"))
except ValueError as error:
    print("Add failed:", error)

for employee in company.items:
    print(employee)
