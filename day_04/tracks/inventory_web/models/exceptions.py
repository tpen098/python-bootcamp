"""Errors raised by the product classes."""


class InsufficientStockError(ValueError):
    """Raised when a sale needs more items than are in stock."""


class NegativeQuantityError(ValueError):
    """Raised when a quantity is below zero."""
