def apply_discount(price, percent):
    if not 0 <= percent <= 100:
        raise ValueError("Percent must be between 0 and 100")

    return price - price * percent / 100
