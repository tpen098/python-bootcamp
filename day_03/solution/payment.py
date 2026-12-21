class CashPayment:
    def __init__(self, amount):
        self.amount = amount

    def total(self):
        return self.amount


class OnlinePayment:
    def __init__(self, amount, fee):
        self.amount = amount
        self.fee = fee

    def total(self):
        return self.amount + self.fee


class DiscountedPayment:
    def __init__(self, amount, discount):
        self.amount = amount
        self.discount = discount

    def total(self):
        return self.amount - self.discount


payments = [
    CashPayment(1_000),
    OnlinePayment(1_000, 25),
    DiscountedPayment(1_000, 150),
]

for payment in payments:
    print(payment.total())
