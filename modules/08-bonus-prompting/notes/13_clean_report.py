staff = [("Ana", 15, 5), ("Ben", 10, 10), ("Carla", 12, 0)]


def days_left(leave_days, days_taken):
    return leave_days - days_taken


def report(staff):
    total = 0
    for name, leave_days, days_taken in staff:
        left = days_left(leave_days, days_taken)
        if left > 0:
            print(f"{name}: {left} days left")
            total += left
        else:
            print(f"{name}: no days left")
    print(f"Total: {total} days")


report(staff)
