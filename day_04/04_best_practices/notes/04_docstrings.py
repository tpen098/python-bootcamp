"""Helpers for the shop's price list."""

VAT_RATE = 0.12


class PriceTag:
    """A price shown on the shelf, VAT included."""

    def __init__(self, price):
        self.price = price

    def net_price(self):
        """Return the price without VAT."""
        return self.price / (1 + VAT_RATE)


help(PriceTag.net_price)
