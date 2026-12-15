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

# Step 4: Each item has a price and a quantity. Read both for three items,
# multiply each pair, add the three subtotals and print the total once.
item_cost_1 = int(input("Item cost 1: "))
item_count_1 = int(input("Item count 1: "))

item_cost_2 = int(input("Item cost 2: "))
item_count_2 = int(input("Item count 2: "))

item_cost_3 = int(input("Item cost 3: "))
item_count_3 = int(input("Item count 3: "))

total = (
    item_cost_1 * item_count_1
    + item_cost_2 * item_count_2
    + item_cost_3 * item_count_3
)
print(total)

# Steps 2 to 8 change this same program. The slides and the list at the
# top of this file say what each step adds.
