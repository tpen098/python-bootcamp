name = "Avocado"
price = 120.0
organic = True

# Store the details in one dictionary
item = {
    "name": name,
    "price": price,
    "organic": organic,
}

# Print each key and value
for key, value in item.items():
    print(f"{key}: {value}")
