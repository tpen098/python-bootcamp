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
        if amount <= 0 or amount > self._balance:
            raise ValueError("Amount must be positive")

        self._balance += amount

    def withdraw(self, amount):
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


class Bank:
    def __init__(self):
        self.items = []

    def add(self, account):
        if self.find(account.account_number) is not None:
            raise ValueError("Account already exists")

        self.items.append(account)

    def find(self, number):
        for account in self.items:
            if account.account_number == number:
                return account

        return None

    def remove(self, number):
        account = self.find(number)

        if account is None:
            raise ValueError("Account not found")

        if account.balance > 0:
            raise ValueError("Withdraw the remaining balance first")

        self.items.remove(account)


def create_sample_bank():
    bank = Bank()
    bank.add(SavingsAccount("A001", "Ana Reyes", 5000))
    bank.add(CurrentAccount("A002", "Ben Cruz", 1200))
    bank.add(SavingsAccount("A003", "Carla Diaz", 0))
    return bank


# Each print shows what it should say. Find out why it doesn't.
bank = create_sample_bank()
carla = bank.find("A003")
ben = bank.find("A002")

carla.deposit(500)
print(carla.balance)  # 500

try:
    ben.withdraw(-100)
except ValueError as error:
    print("Withdraw failed:", error)  # Withdraw failed: Amount must be positive
print(ben.balance)  # 1200
