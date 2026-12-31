"""Errors raised by the employee classes."""


class InsufficientLeaveError(ValueError):
    """Raised when an employee asks for more leave than they have."""


class NegativeDaysError(ValueError):
    """Raised when a number of days is below zero."""
