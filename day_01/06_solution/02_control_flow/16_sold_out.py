menu = ["tea", "cake", "pie"]
sold_out = "cake"

for dish in menu:
    if dish == sold_out:
        continue
    print(dish)
