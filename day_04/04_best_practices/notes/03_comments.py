VAT_RATE = 0.12
SHIPPING_FEE = 100

price = 1500

# Add the shipping fee to the price
price = price + SHIPPING_FEE

# Shelf prices already include VAT, so take it out for the tax report
net_price = price / (1 + VAT_RATE)

print(f"{net_price:.2f}")
