class CashPayment:
    def __init__(self, amount):
        self.amount = amount

    def total(self):
        return self.amount


class OnlinePayment:
    def __init__(self, amount, fee):
        # TODO: Store amount and fee
        pass

    def total(self):
        # TODO: Return amount + fee
        pass


class DiscountedPayment:
    def __init__(self, amount, discount):
        # TODO: Store amount and discount
        pass

    def total(self):
        # TODO: Return amount - discount
        pass


payments = [
    CashPayment(1_000),
    OnlinePayment(1_000, 25),
    DiscountedPayment(1_000, 150),
]

for payment in payments:
    print(payment.total())
