from datetime import date


def next_birthday(month: int, day: int, today: date) -> date:
    """Return the date of the next birthday on or after today

    A February 29 birthday falls on March 1 in years that are not leap years
    """
    for year in [today.year, today.year + 1]:
        try:
            birthday = date(year, month, day)
        except ValueError:
            birthday = date(year, 3, 1)

        if birthday >= today:
            return birthday


def days_until(month: int, day: int, today: date) -> int:
    """Return how many days are left until the next birthday"""
    return (next_birthday(month, day, today) - today).days


print(days_until(12, 25, date(2026, 12, 17)))  # 8
print(days_until(12, 17, date(2026, 12, 17)))  # 0
print(days_until(1, 1, date(2026, 12, 17)))  # 15
print(next_birthday(2, 29, date(2026, 12, 17)))  # 2027-03-01
print(next_birthday(12, 25, date(2026, 12, 17)).strftime("%A"))  # Friday

while True:
    try:
        month = int(input("Birthday month (1-12): "))
        day = int(input("Birthday day: "))
        date(2024, month, day)
        break
    except ValueError:
        print("That date doesn't exist, try again")

today = date.today()
remaining = days_until(month, day, today)

if remaining == 0:
    print("Happy birthday!")
else:
    weekday = next_birthday(month, day, today).strftime("%A")
    unit = "day" if remaining == 1 else "days"
    print(f"Your birthday is in {remaining} {unit}, on a {weekday}")
