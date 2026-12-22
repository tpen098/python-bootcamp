players = [["Ana", 72], ["Ben", 95]]

# TODO: Make the backup independent, so it still shows Ana with 72
backup = players

players[0][1] = 100

print(players)
print(backup)
