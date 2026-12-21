"""Errors raised by the product classes."""


class InsufficientStockError(ValueError):
    """Raised when a sale asks for more than the stock on hand."""
