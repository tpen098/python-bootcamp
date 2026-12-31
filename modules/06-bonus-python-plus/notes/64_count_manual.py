votes = ["Ana", "Ben", "Ana", "Carla", "Ana", "Ben"]
counts = {}

for vote in votes:
    if vote in counts:
        counts[vote] += 1
    else:
        counts[vote] = 1

print(counts)
