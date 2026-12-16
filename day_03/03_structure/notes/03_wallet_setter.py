class Wallet:
    def __init__(self, initial_amount=0):
        self._amount = initial_amount

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, new_amount):
        if new_amount < 0:
            raise ValueError("Amount cannot be negative")

        self._amount = new_amount


budget = Wallet(1000)
budget.amount += 500
print("Budget:", budget.amount)

budget.amount = -1
