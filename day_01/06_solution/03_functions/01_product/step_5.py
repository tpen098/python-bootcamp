"""
Product (Day 1, Functions)

Stay in this file for every step. Each slide tells you which step you are on.
Core steps are for everyone. Stretch steps are for fast finishers or homework.

Step 1  Stretch   5 min  line_generator(): def and call
Step 2  Stretch   5 min  line_generator(number): one parameter
Step 3  Core      5 min  product(x, y, z): several parameters
Step 4  Stretch   5 min  A default value for z
Step 5  Core      5 min  return instead of print

Fell behind? Each step has a finished copy of this file in
    day_01/06_solution/03_functions/01_product/step_N.py
step_N.py has steps 1 to N done. Copy it over this file and carry on.
"""

# Steps 1 and 2: line_generator(number) prints Line 1 to Line <number>.
def line_generator(number):
    for line in range(1, number + 1):
        print(f"Line {line}")


line_generator(4)

# Steps 3 to 5: product returns the product, and the caller prints it.
def product(x, y, z=1):
    return x * y * z


print(product(1, 1, 1))  # 1
print(product(1, 2, 3))  # 6
print(product(2, 5, 10))  # 100
print(product(3, 3))  # 9

result = product(2, 5)
print(result)  # 10
