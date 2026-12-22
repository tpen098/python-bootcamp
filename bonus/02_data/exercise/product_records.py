import sqlite3

products = [("P001", "Mouse", 25), ("P002", "Keyboard", 10)]

connection = sqlite3.connect(":memory:")  # No file, just for practice

# TODO: Create a products table with product_code, name, and stock
# TODO: Insert both products
# TODO: Take 5 from the stock of P001
# TODO: Print every row

connection.close()
