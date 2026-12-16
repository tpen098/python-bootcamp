# Track: Inventory Management System
# Build every step in this one file.

# Step 1: Product
# TODO: Product(product_code, name, stock=0) stores all three values
# TODO: restock(quantity) adds to stock
# TODO: sell(quantity) takes from stock
# TODO: rename(new_name) raises ValueError for a blank name, then saves the stripped name
# TODO: __str__ returns "P001 Keyboard (10)"


keyboard = None  # TODO: Product("P001", "Keyboard", 10)
mouse = None  # TODO: Product("P002", "Mouse", 25)

keyboard.sell(3)
keyboard.restock(5)
keyboard.rename("Mech Keyboard")

print(keyboard)
print(mouse)
