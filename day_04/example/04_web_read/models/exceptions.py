"""Errors raised by the employee classes."""


class InsufficientLeaveError(ValueError):
    """Raised when an employee asks for more leave than they have."""
