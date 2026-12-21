sizes = ["S", "M"]
colors = ["red", "blue", "black"]

variants = []
for size in sizes:
    for color in colors:
        variants.append(f"{color} {size}")
print(variants)
