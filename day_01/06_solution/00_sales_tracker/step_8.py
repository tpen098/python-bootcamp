"""
Sales Tracker (Day 1, the program you grow all day)

Stay in this file for every step. Each slide tells you which step you are on.
Core steps are for everyone. Stretch steps are for fast finishers or homework.

Step 1  Core      5 min  Basics: read three expenses with input()
Step 2  Core      5 min  Basics: int() and a total
Step 3  Core      5 min  Basics: an f-string summary
Step 4  Core     15 min  Checkpoint 1: price x quantity for three items
Step 5  Core     15 min  Checkpoint 2: any number of items with a for loop
Step 6  Core     10 min  While loop: add, sub and exit commands
Step 7  Core     15 min  Checkpoint 3: one function per command
Step 8  Core     15 min  Checkpoint 4: retry on bad numbers

Prices are whole pesos, so int() is enough. Want centavos? Use float() for the
price as a Stretch idea.

Fell behind? Each step has a finished copy of this file in
    day_01/06_solution/00_sales_tracker/step_N.py
step_N.py has steps 1 to N done. Copy it over this file and carry on.
"""

# Step 8: Keep the tracker running when an entry is invalid.
# get_number() asks until it gets a whole number that is zero or more.
def get_number(instructions):
    invalid = True

    while invalid:
        number = input(instructions)

        try:
            number = int(number)

            if number < 0:
                raise ValueError("Number must not be negative.")

            invalid = False

        except ValueError:
            print("Input not a positive number. Try again.")

    return number



def add(total):
    item_cost = get_number("Enter item cost: ")
    item_count = get_number("Enter item count: ")
    return total + item_cost * item_count


def sub(total):
    item_cost = get_number("Enter item cost: ")
    item_count = get_number("Enter item count: ")
    return total - item_cost * item_count


def show(total):
    print("Total:", total)


def main():
    total = 0
    running = True
    while running:
        command = input("Provide command: ")

        if command == "add":
            total = add(total)
        elif command == "sub":
            total = sub(total)
        elif command == "show":
            show(total)
        elif command == "exit":
            running = False


main()
