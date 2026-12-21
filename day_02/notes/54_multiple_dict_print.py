wishlist = [
    {
        'Name': 'Smartphone',
        'Price': 70_000.00,
        'Stock': 25
    },
    {
        'Name': 'Headphones',
        'Price': 10_000.00,
        'Stock': 50
    },
]

for order in wishlist:
    print("Order:")

    for key, value in order.items():
        print(f"\t{key}: {value}")

    print()
