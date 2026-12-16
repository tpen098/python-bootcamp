# Track: Personal Banking System
# Build every step in this one file.

# Step 1: BankAccount
# TODO: BankAccount(account_number, owner, balance=0) stores all three values
# TODO: deposit(amount) adds to balance
# TODO: withdraw(amount) takes from balance
# TODO: rename(new_owner) raises ValueError for a blank owner, then saves the stripped owner
# TODO: __str__ returns "A001 Ana Reyes (PHP 5,000)"


ana = None  # TODO: BankAccount("A001", "Ana Reyes", 5000)
ben = None  # TODO: BankAccount("A002", "Ben Cruz", 1200)

ana.withdraw(1000)
ana.deposit(500)
ana.rename("Ana R. Reyes")

print(ana)
print(ben)
