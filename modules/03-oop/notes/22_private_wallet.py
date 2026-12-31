class Wallet:
    def __init__(self, initial_amount=0):
        self.__amount = initial_amount

    @property
    def amount(self):
        return self.__amount


budget = Wallet(1000)
print("Budget:", budget.amount)
print(budget.__amount)
