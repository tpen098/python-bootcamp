"""Errors raised by the account classes."""


class InsufficientFundsError(ValueError):
    """Raised when a withdrawal and its fee are more than the balance."""
