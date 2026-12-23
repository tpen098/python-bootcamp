players = [("Ana", 72), ("Ben", 95), ("Carla", 88)]


def get_score(player):
    return player[1]


print(sorted(players, key=get_score))
