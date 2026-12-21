class Wallet:
    def __init__(self, initial_amount=0):
        self._amount = initial_amount

    @property
    def amount(self):
        return self._amount

    def spend(self, cost):
        if cost > self._amount:
            raise ValueError("Not enough money")

        self._amount -= cost


budget = Wallet(1000)
budget.spend(250)
print("Budget:", budget.amount)
