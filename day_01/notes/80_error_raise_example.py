def withdraw(balance, amount):
    if amount < 0:
        raise ValueError("Withdraw amount must be positive")
    if balance < amount:
        raise ValueError("Insufficient funds")

    new_balance = balance - amount
    return new_balance
