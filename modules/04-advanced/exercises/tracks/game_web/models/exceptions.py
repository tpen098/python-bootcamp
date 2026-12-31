"""Errors raised by the character classes."""


class InsufficientEnergyError(ValueError):
    """Raised when a character tries a skill without enough energy."""


class NegativeAmountError(ValueError):
    """Raised when an amount of health or energy is below zero."""
