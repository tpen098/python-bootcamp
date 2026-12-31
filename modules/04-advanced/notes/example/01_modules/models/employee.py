from abc import ABC, abstractmethod

from models.exceptions import InsufficientLeaveError, NegativeDaysError


class Employee(ABC):
    def __init__(self, employee_id, name, leave_days=0):
        if leave_days < 0:
            raise NegativeDaysError("Leave days cannot be negative")

        self.employee_id = employee_id
        self.name = name
        self._leave_days = leave_days

    @property
    def leave_days(self):
        return self._leave_days

    @leave_days.setter
    def leave_days(self, days):
        if days < 0:
            raise NegativeDaysError("Leave days cannot be negative")

        self._leave_days = days

    def add_leave(self, days):
        if days < 0:
            raise NegativeDaysError("Days cannot be negative")

        self._leave_days += days

    def take_leave(self, days):
        if days < 0:
            raise NegativeDaysError("Days cannot be negative")

        if days > self._leave_days:
            raise InsufficientLeaveError(f"Only {self._leave_days} leave days left")

        self._leave_days -= days

    @abstractmethod
    def calculate_pay(self, days):
        pass

    def __str__(self):
        return f"{self.employee_id} {self.name} ({self._leave_days} days)"


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, leave_days=0, daily_rate=1200):
        super().__init__(employee_id, name, leave_days)
        self.daily_rate = daily_rate

    def calculate_pay(self, days):
        return self.daily_rate * days


class PartTimeEmployee(Employee):
    def calculate_pay(self, days):
        return 600 * days
