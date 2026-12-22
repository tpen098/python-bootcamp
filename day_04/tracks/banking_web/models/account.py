"""Bank accounts, their balance, and their fees."""

from abc import ABC, abstractmethod

from models.exceptions import InsufficientFundsError, NegativeAmountError


class BankAccount(ABC):
    """An account with a number, an owner, and a balance in pesos."""

    def __init__(self, account_number: str, owner: str, balance: int = 0) -> None:
        if balance < 0:
            raise NegativeAmountError("Balance cannot be negative")

        self.account_number = account_number
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> int:
        return self._balance

    def deposit(self, amount: int) -> None:
        """Add money to the balance."""
        if amount < 0:
            raise NegativeAmountError("Amount cannot be negative")

        self._balance += amount

    def withdraw(self, amount: int) -> None:
        """Take out money plus the fee, or raise InsufficientFundsError."""
        if amount < 0:
            raise NegativeAmountError("Amount cannot be negative")

        total = amount + self.calculate_fee()

        if total > self._balance:
            raise InsufficientFundsError(f"Need PHP {total:,} but only PHP {self._balance:,} available")

        self._balance -= total

    @abstractmethod
    def calculate_fee(self) -> int:
        """Return the fee for one withdrawal."""
        pass

    def __str__(self) -> str:
        return f"{self.account_number} {self.owner} (PHP {self._balance:,})"


class SavingsAccount(BankAccount):
    """An account with free withdrawals."""

    def calculate_fee(self) -> int:
        return 0


class CurrentAccount(BankAccount):
    """An account that charges PHP 15 per withdrawal."""

    def calculate_fee(self) -> int:
        return 15
