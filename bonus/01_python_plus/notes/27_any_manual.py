scores = [90, 68, 85]
has_failed = False

for score in scores:
    if score < 75:
        has_failed = True
        break

print(has_failed)
