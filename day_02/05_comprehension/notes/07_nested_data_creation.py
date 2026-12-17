sizes = ["S", "M"]
colors = ["red", "blue", "black"]

variants = [
    f"{color} {size}"
    for size in sizes
    for color in colors
]
print(variants)
