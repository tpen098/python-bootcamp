# Track: RPG Character Manager
# Build every part in this one file.

# Character
# TODO: Character(character_id, name, health=100, energy=50) stores all four values
# TODO: heal(amount) adds to health
# TODO: take_damage(amount) takes from health
# TODO: rest() adds 10 to energy


aria = None  # TODO: Character("C001", "Aria")
bram = None  # TODO: Character("C002", "Bram", health=70)

aria.take_damage(30)
aria.heal(10)
bram.rest()

print(aria.character_id, aria.name, aria.health, aria.energy)
print(bram.character_id, bram.name, bram.health, bram.energy)
