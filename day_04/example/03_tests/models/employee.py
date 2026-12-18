"""Employees and the leave they can take."""

from abc import ABC, abstractmethod
from datetime import datetime

from models.exceptions import InsufficientLeaveError


class Employee(ABC):
    """An employee with a fixed ID and a balance of leave days."""

    def __init__(self, employee_id: str, name: str, leave_days: int = 0) -> None:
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
    def leave_days(self) -> int:
        return self._leave_days

    def record(self, action: str) -> None:
        """Add a timestamped line to the history."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{timestamp} {action}")

    def rename(self, new_name: str) -> None:
        """Change the name. The ID never changes."""
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def add_leave(self, days: int) -> None:
        if days <= 0:
            raise ValueError("Days must be positive")

        self._leave_days += days
        self.record(f"Added {days} leave days")

    def take_leave(self, days: int) -> None:
        """Use leave days, or raise InsufficientLeaveError if there are too few."""
        if days <= 0:
            raise ValueError("Days must be positive")

        if days > self._leave_days:
            raise InsufficientLeaveError(f"Only {self._leave_days} leave days left")

        self._leave_days -= days
        self.record(f"Took {days} leave days")

    @abstractmethod
    def calculate_pay(self, days: int) -> float:
        """Return the pay for a number of working days."""
        pass

    def __str__(self) -> str:
        return f"{self.employee_id} {self.name} ({self._leave_days} days)"


class FullTimeEmployee(Employee):
    """An employee paid a daily rate."""

    def __init__(
        self, employee_id: str, name: str, leave_days: int = 0, daily_rate: float = 1200.0
    ) -> None:
        super().__init__(employee_id, name, leave_days)
        self.daily_rate = daily_rate

    def calculate_pay(self, days: int) -> float:
        return self.daily_rate * days


class PartTimeEmployee(Employee):
    """An employee paid PHP 600 per day."""

    def calculate_pay(self, days: int) -> float:
        return 600 * days
