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

# Step 6: Replace the for loop with a command loop.
# "add" adds an item, "sub" removes one, "exit" stops. Print the total after
# every add or sub.
total = 0
running = True
while running:
    command = input("Provide command: ")

    if command == "add":
        item_cost = int(input("Enter item cost: "))
        item_count = int(input("Enter item count: "))
        total += item_cost * item_count
        print("Total:", total)
    elif command == "sub":
        item_cost = int(input("Enter item cost: "))
        item_count = int(input("Enter item count: "))
        total -= item_cost * item_count
        print("Total:", total)
    elif command == "exit":
        running = False

# Steps 2 to 8 change this same program. The slides and the list at the
# top of this file say what each step adds.
