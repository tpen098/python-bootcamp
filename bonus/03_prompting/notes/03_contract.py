class Employee:
    def cancel_leave(self, days: int) -> None:
        """Return taken leave days to the balance.

        Raise ValueError if days is not positive
        or is more than the days taken.
        """
