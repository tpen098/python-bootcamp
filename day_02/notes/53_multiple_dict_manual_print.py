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
    print("\tName:", order['Name'])
    print("\tPrice:", order['Price'])
    print("\tStock:", order['Stock'])
    print()
