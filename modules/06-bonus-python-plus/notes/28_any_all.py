scores = [90, 68, 85]

print(any(score < 75 for score in scores))
print(all(score >= 75 for score in scores))
