stock = 0

print(stock or "Unknown")
print("Unknown" if stock is None else stock)
