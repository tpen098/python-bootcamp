class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def rename(self, new_owner):
        if not new_owner.strip():
            raise ValueError("Owner cannot be empty")

        self.owner = new_owner.strip()

    def __str__(self):
        return f"{self.account_number} {self.owner} (PHP {self.balance:,})"


ana = BankAccount("A001", "Ana Reyes", 5000)
ben = BankAccount("A002", "Ben Cruz", 1200)

ana.withdraw(1000)
ana.deposit(500)
ana.rename("Ana R. Reyes")

print(ana)
print(ben)
