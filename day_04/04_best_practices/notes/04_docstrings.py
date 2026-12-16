"""Helpers for the shop's price list."""


def net_price(price):
    """Return the price without VAT."""
    return price / 1.12


help(net_price)
