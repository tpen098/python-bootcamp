players = [("Ana", 72), ("Ben", 95), ("Carla", 88)]

print(sorted(players, key=lambda player: player[1]))
print(max(players, key=lambda player: player[1]))
