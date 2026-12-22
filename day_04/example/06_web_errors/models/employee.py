"""Employees and the leave they can take."""

from abc import ABC, abstractmethod

from models.exceptions import InsufficientLeaveError, NegativeDaysError


class Employee(ABC):
    """An employee with an ID, a name, and a balance of leave days."""

    def __init__(self, employee_id: str, name: str, leave_days: int = 0) -> None:
        if leave_days < 0:
            raise NegativeDaysError("Leave days cannot be negative")

        self.employee_id = employee_id
        self.name = name
        self._leave_days = leave_days

    @property
    def leave_days(self) -> int:
        return self._leave_days

    @leave_days.setter
    def leave_days(self, days: int) -> None:
        if days < 0:
            raise NegativeDaysError("Leave days cannot be negative")

        self._leave_days = days

    def add_leave(self, days: int) -> None:
        """Add days to the leave balance."""
        if days < 0:
            raise NegativeDaysError("Days cannot be negative")

        self._leave_days += days

    def take_leave(self, days: int) -> None:
        """Use leave days, or raise InsufficientLeaveError if there are too few."""
        if days < 0:
            raise NegativeDaysError("Days cannot be negative")

        if days > self._leave_days:
            raise InsufficientLeaveError(f"Only {self._leave_days} leave days left")

        self._leave_days -= days

    @abstractmethod
    def calculate_pay(self, days: int) -> int:
        """Return the pay for a number of working days."""
        pass

    def __str__(self) -> str:
        return f"{self.employee_id} {self.name} ({self._leave_days} days)"


class FullTimeEmployee(Employee):
    """An employee paid a daily rate."""

    def __init__(
        self, employee_id: str, name: str, leave_days: int = 0, daily_rate: int = 1200
    ) -> None:
        super().__init__(employee_id, name, leave_days)
        self.daily_rate = daily_rate

    def calculate_pay(self, days: int) -> int:
        return self.daily_rate * days


class PartTimeEmployee(Employee):
    """An employee paid PHP 600 per day."""

    def calculate_pay(self, days: int) -> int:
        return 600 * days
