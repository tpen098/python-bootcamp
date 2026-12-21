# Track: Personal Banking System
# Build every part in this one file.

# BankAccount
# TODO: BankAccount(account_number, owner, balance=0) stores all three values
# TODO: deposit(amount) adds to balance
# TODO: withdraw(amount) takes from balance


ana = None  # TODO: BankAccount("A001", "Ana Reyes", 5000)
ben = None  # TODO: BankAccount("A002", "Ben Cruz", 1200)

ana.withdraw(1000)
ana.deposit(500)

print(ana.account_number, ana.owner, ana.balance)
print(ben.account_number, ben.owner, ben.balance)
