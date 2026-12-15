wishlist = [
    {"name": "Avocado", "price": 120.0, "organic": True},
    {"name": "Rice", "price": 55.5, "organic": False},
    {"name": "Honey", "price": 350.0, "organic": True},
]
budget = 200

# Print each item's name and price
total = 0
for item in wishlist:
    print(f"{item['name']}: {item['price']}")
    total += item["price"]

# Print the total price of the wishlist
print("Total:", total)

# Print the names of the items within the budget
print("Within budget:")
for item in wishlist:
    if item["price"] <= budget:
        print(item["name"])
