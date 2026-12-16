from abc import ABC, abstractmethod
from datetime import datetime

from models.exceptions import InsufficientFundsError


class BankAccount(ABC):
    def __init__(self, account_number, owner, balance=0):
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
    def balance(self):
        return self._balance

    def record(self, action):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{timestamp} {action}")

    def rename(self, new_owner):
        if not new_owner.strip():
            raise ValueError("Owner cannot be empty")

        self.owner = new_owner.strip()

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._balance += amount
        self.record(f"Deposited PHP {amount:,}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        total = amount + self.calculate_fee()

        if total > self._balance:
            raise InsufficientFundsError(f"Need PHP {total:,} but only PHP {self._balance:,} available")

        self._balance -= total
        self.record(f"Withdrew PHP {amount:,}")

    @abstractmethod
    def calculate_fee(self):
        pass

    def __str__(self):
        return f"{self.account_number} {self.owner} (PHP {self._balance:,})"


class SavingsAccount(BankAccount):
    def calculate_fee(self):
        return 0


class CurrentAccount(BankAccount):
    def calculate_fee(self):
        return 15
