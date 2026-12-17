from datetime import date


def next_birthday(month: int, day: int, today: date) -> date:
    """Return the date of the next birthday on or after today

    A February 29 birthday falls on March 1 in years that are not leap years
    """
    pass


def days_until(month: int, day: int, today: date) -> int:
    """Return how many days are left until the next birthday"""
    pass


print(days_until(12, 25, date(2026, 12, 17)))  # 8
print(days_until(12, 17, date(2026, 12, 17)))  # 0
print(days_until(1, 1, date(2026, 12, 17)))  # 15
print(next_birthday(2, 29, date(2026, 12, 17)))  # 2027-03-01
print(next_birthday(12, 25, date(2026, 12, 17)).strftime("%A"))  # Friday

# TODO: Ask "Birthday month (1-12): " and "Birthday day: " until they make a real date
# TODO: Print "That date doesn't exist, try again" when they don't (date(2024, month, day) raises ValueError)
# TODO: Print "Happy birthday!" today, otherwise "Your birthday is in 45 days, on a Saturday"
