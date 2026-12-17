import re

# You can use a custom input
s = "apple pie, pineapple juice, apple tart"

# Replace every instance of "apple" with "buko"
print(re.sub(r'\bapple\b', 'buko', s))

# buko pie, pineapple juice, buko tart
