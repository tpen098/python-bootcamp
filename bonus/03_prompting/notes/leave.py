class Employee:
    def __init__(self, name, leave_days=0):
        self.name = name
        self.leave_days = leave_days
        self.days_taken = 0

    def take_leave(self, days):
        self.leave_days -= days
        self.days_taken += days

    def cancel_leave(self, days: int) -> None:
        """Return taken leave days to the balance.

        Raise ValueError if days is not positive
        or is more than the days taken.
        """
        if days <= 0:
            raise ValueError("Days must be positive")

        if days > self.days_taken:
            raise ValueError("Cannot cancel more than the days taken")

        self.leave_days += days
        self.days_taken -= days
