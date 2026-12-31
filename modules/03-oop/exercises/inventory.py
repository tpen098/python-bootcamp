# Track: Inventory Management System
# Build every part in this one file.

# Product
# TODO: Product(product_code, name, stock=0) stores all three values
# TODO: restock(quantity) adds to stock
# TODO: sell(quantity) takes from stock


keyboard = None  # TODO: Product("P001", "Keyboard", 10)
mouse = None  # TODO: Product("P002", "Mouse", 25)

keyboard.sell(3)
keyboard.restock(5)

print(keyboard.product_code, keyboard.name, keyboard.stock)
print(mouse.product_code, mouse.name, mouse.stock)
