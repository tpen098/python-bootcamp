import random

names = ["Ana", "Ben", "Carla", "Dan", "Ella"]

print(random.randint(1, 6))
print(random.choice(names))
print(random.sample(names, 2))

random.shuffle(names)
print(names)
