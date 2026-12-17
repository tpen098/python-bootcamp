from abc import ABC, abstractmethod
from datetime import datetime

from models.exceptions import InsufficientLeaveError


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
        self.history = []

    @property
    def leave_days(self):
        return self._leave_days

    def record(self, action):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{timestamp} {action}")

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def add_leave(self, days):
        if days <= 0:
            raise ValueError("Days must be positive")

        self._leave_days += days
        self.record(f"Added {days} leave days")

    def take_leave(self, days):
        if days <= 0:
            raise ValueError("Days must be positive")

        if days > self._leave_days:
            raise InsufficientLeaveError(f"Only {self._leave_days} leave days left")

        self._leave_days -= days
        self.record(f"Took {days} leave days")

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
