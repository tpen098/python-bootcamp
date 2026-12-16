from abc import ABC, abstractmethod


class InsufficientFundsError(ValueError):
    pass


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

    @property
    def balance(self):
        return self._balance

    def rename(self, new_owner):
        if not new_owner.strip():
            raise ValueError("Owner cannot be empty")

        self.owner = new_owner.strip()

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        total = amount + self.calculate_fee()

        if total > self._balance:
            raise InsufficientFundsError(f"Need PHP {total:,} but only PHP {self._balance:,} available")

        self._balance -= total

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


account = CurrentAccount("A002", "Ben Cruz", 1200)

try:
    account.withdraw(5000)
except InsufficientFundsError as error:
    print("Withdraw failed:", error)

print(account)
