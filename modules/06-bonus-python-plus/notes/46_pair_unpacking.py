prices = {"Coffee": 120, "Tea": 90}
stocks = {"Coffee": 5, "Tea": 12}

for (item, price), (_, stock) in zip(prices.items(), stocks.items()):
    print(item, price * stock)
