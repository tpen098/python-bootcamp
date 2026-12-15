"""
Bookmarks loop drills (Day 1, Control flow)

Stay in this file for every step. Each slide tells you which step you are on.
Core steps are for everyone. Stretch steps are for fast finishers or homework.

Step 1  Stretch   3 min  A list of websites
Step 2  Core      5 min  for over a list
Step 3  Stretch   5 min  range(n) to repeat
Step 4  Core      5 min  range(end + 1) to count
Step 5  Stretch   5 min  range(start, stop)
Step 6  Stretch   5 min  range with a step
Step 7  Stretch   5 min  break
Step 8  Stretch   5 min  continue

Each step is its own small block, so running the file runs every block.

Fell behind? Each step has a finished copy of this file in
    day_01/06_solution/02_control_flow/02_bookmarks/step_N.py
step_N.py has steps 1 to N done. Copy it over this file and carry on.
"""

# Step 1: Fill the list with your favorite websites, then print the whole list
websites = ["youtube.com", "reddit.com", "google.com"]
print(websites)

# Step 2: Print the websites one per line with a for loop
for website in websites:
    print(website)

# Step 3: Repetition. Print the message eleven times with a loop
message = "This is a very long message that's hard to type"
for _ in range(11):
    print(message)

# Step 4: Counting. Print the numbers 0 to end, including end
end = 3  # Try other numbers
for number in range(end + 1):
    print(number)

# Step 5: Counting from start. Print the numbers start to end, including end
start = 2
end = 5
for number in range(start, end + 1):
    print(number)

# Step 6: Tens. Print 10, 20, 30, ..., 100, one number per line
for number in range(10, 100 + 1, 10):
    print(number)

# Step 7: Search. Print the item when you find it, then stop the loop with break
items = ["rice", "noodles", "toyo", "spam", "coffee"]
item_to_find = "spam"

for item in items:
    if item == item_to_find:
        print("Item found:", item)
        break

# Step 8: Skip Range. Use continue to skip 20 through 80
for item in range(100):
    if 20 <= item <= 80:
        continue

    print(item)
