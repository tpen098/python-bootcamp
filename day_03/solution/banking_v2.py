class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount + self.calculate_fee()

    def rename(self, new_owner):
        if not new_owner.strip():
            raise ValueError("Owner cannot be empty")

        self.owner = new_owner.strip()

    def calculate_fee(self):
        raise NotImplementedError()

    def __str__(self):
        return f"{self.account_number} {self.owner} (PHP {self.balance:,})"


class SavingsAccount(BankAccount):
    def calculate_fee(self):
        return 0


class CurrentAccount(BankAccount):
    def calculate_fee(self):
        return 15


accounts = [
    SavingsAccount("A001", "Ana Reyes", 5000),
    CurrentAccount("A002", "Ben Cruz", 1200),
]

for account in accounts:
    account.withdraw(100)
    print(account)
