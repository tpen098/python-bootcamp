# Your Day 1 wishlist item, as three variables
name = "Avocado"
price = 120.0
organic = True

# Store the same details in one dictionary
item = {
    "name": name,
    "price": price,
    "organic": organic,
}

# Print each key and value on its own line
for key, value in item.items():
    print(f"{key}: {value}")
