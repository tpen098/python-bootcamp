class Wallet:
    def __init__(self, amount=0):
        self._amount = amount

    @property
    def amount(self):
        return self._amount

    def spend(self, cost):
        if cost > self._amount:
            raise ValueError("Not enough money")

        self._amount -= cost
