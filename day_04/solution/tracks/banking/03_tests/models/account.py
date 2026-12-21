"""Bank accounts and the fees they charge."""

from abc import ABC, abstractmethod
from datetime import datetime

from models.exceptions import InsufficientFundsError


class BankAccount(ABC):
    """An account with a fixed number, an owner, and a protected balance."""

    def __init__(self, account_number: str, owner: str, balance: int = 0) -> None:
        if not account_number.isalnum():
            raise ValueError("Account number must use only letters and digits")
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.account_number = account_number
        self.owner = ""
        self.rename(owner)
        self._balance = balance
        self.history = []

    @property
    def balance(self) -> int:
        return self._balance

    def record(self, action: str) -> None:
        """Add a timestamped line to the history."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{timestamp} {action}")

    def rename(self, new_owner: str) -> None:
        """Change the owner. The account number never changes."""
        if not new_owner.strip():
            raise ValueError("Owner cannot be empty")

        self.owner = new_owner.strip()

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._balance += amount
        self.record(f"Deposited PHP {amount:,}")

    def withdraw(self, amount: int) -> None:
        """Take out an amount plus the fee, or raise InsufficientFundsError."""
        if amount <= 0:
            raise ValueError("Amount must be positive")

        total = amount + self.calculate_fee()

        if total > self._balance:
            raise InsufficientFundsError(f"Need PHP {total:,} but only PHP {self._balance:,} available")

        self._balance -= total
        self.record(f"Withdrew PHP {amount:,}")

    @abstractmethod
    def calculate_fee(self) -> int:
        """Return the fee for one withdrawal."""
        pass

    def __str__(self) -> str:
        return f"{self.account_number} {self.owner} (PHP {self._balance:,})"


class SavingsAccount(BankAccount):
    """An account with no withdrawal fee."""

    def calculate_fee(self) -> int:
        return 0


class CurrentAccount(BankAccount):
    """An account that charges PHP 15 per withdrawal."""

    def calculate_fee(self) -> int:
        return 15
