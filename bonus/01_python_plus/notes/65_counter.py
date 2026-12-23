from collections import Counter

votes = ["Ana", "Ben", "Ana", "Carla", "Ana", "Ben"]
counts = Counter(votes)

print(counts["Ana"])
print(counts["Zoe"])
print(counts.most_common(2))
