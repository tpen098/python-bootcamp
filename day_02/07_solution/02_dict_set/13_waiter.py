orders = {}

order = input("Enter order: ")
while order:
    count = int(input("Enter how many: "))

    # Record the person’s order
    # If the order already exists, just add the count
    if order in orders:
        orders[order] += count
    else:
        orders[order] = count

    order = input("Enter order: ")

print(orders)
