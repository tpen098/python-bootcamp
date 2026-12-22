names = ("Ana", "Ben", "Carla")
scores = (90, 85, 72)

for index, (name, score) in enumerate(zip(names, scores), start=1):
    print(index, name, score)
