"""
Login System (Day 1, Control flow)

Stay in this file for every step. Each slide tells you which step you are on.
Core steps are for everyone. Stretch steps are for fast finishers or homework.

Step 1  Stretch   5 min  Height requirement: >=
Step 2  Stretch   5 min  Valid score: chained comparison
Step 3  Stretch   5 min  Password check: ==
Step 4  Stretch   5 min  Access Granted: if
Step 5  Core      8 min  Access level per username: if and elif
Step 6  Stretch   5 min  Unknown user: else after elif
Step 7  Core      5 min  Access Denied: if and else
Step 8  Core      8 min  Username and password: and
Step 9  Stretch   8 min  Admin account: or

Steps 1 and 2 use fixed values so the file only asks for input from step 3 on.
Change the value and run again to test each case.

Fell behind? Each step has a finished copy of this file in
    day_01/06_solution/02_control_flow/01_login_system/step_N.py
step_N.py has steps 1 to N done. Copy it over this file and carry on.
"""

# Step 1: Height requirement. Can the rider (in cm) go on the ride?
minimum_height = 138
user_height = 137  # Try 137, 138 and 139

can_enter_ride = user_height >= minimum_height
print("Can enter the ride:", can_enter_ride)

# Step 2: Valid score. Is the number from 0 through 100?
min_number = 0
max_number = 100
number = 101  # Try -1, 0, 100 and 101

valid_score = min_number <= number <= max_number
print("Valid score:", valid_score)

# Steps 3 to 9: Login system (you can change the values)
correct_username = "user"
correct_password = "pass"
admin_username = "admin"
admin_password = "admin"

username_input = input("Please provide username: ")
password_input = input("Please provide password: ")

# Step 9: Accept the regular account or the admin account
correct_credentials = (
    (username_input == correct_username and password_input == correct_password)
    or (username_input == admin_username and password_input == admin_password)
)

if correct_credentials:
    print("Access Granted")
else:
    print("Access Denied")

# Steps 5 and 6: Access level for the username
if username_input == "admin":
    print("Full access")
elif username_input == "staff":
    print("Edit access")
elif username_input == "user":
    print("View access")
else:
    print("Unknown user")
