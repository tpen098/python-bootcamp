from collections import deque

recent = deque(maxlen=3)

for page in ["Home", "Shop", "Cart", "Checkout"]:
    recent.append(page)

print(recent)
