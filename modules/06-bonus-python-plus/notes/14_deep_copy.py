from copy import deepcopy

seats = [["Ana", "Ben"], ["Carla", "Dan"]]
copied = deepcopy(seats)

copied[0][0] = "Zoe"

print(seats)
