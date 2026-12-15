menu = ["adobo", "lechon", "pancit"]
sold_out = "lechon"

for dish in menu:
    if dish == sold_out:
        continue
    print(dish)
