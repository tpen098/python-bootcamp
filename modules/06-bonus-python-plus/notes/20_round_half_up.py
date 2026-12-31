from decimal import Decimal, ROUND_HALF_UP

amount = Decimal("2.5")

print(round(amount))
print(amount.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
