import sqlite3

products = [("P001", "Mouse", 25), ("P002", "Keyboard", 10)]

# Practice database: kept in memory, with no file
connection = sqlite3.connect(":memory:")

# TODO: Create a products table: product_code, name, stock
# TODO: Insert both products
# TODO: Take 5 from the stock of P001
# TODO: Print every row

connection.close()
