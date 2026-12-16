# Track: RPG Character Manager
# Build every step in this one file.

# Step 1: Character
# TODO: Character(character_id, name, health=100, energy=50) stores all four values
# TODO: Also store max_energy, which starts equal to energy
# TODO: heal(amount) adds to health
# TODO: take_damage(amount) takes from health
# TODO: rest() sets energy back to max_energy
# TODO: rename(new_name) raises ValueError for a blank name, then saves the stripped name
# TODO: __str__ returns "C001 Aria (100 HP)"


aria = None  # TODO: Character("C001", "Aria")
bram = None  # TODO: Character("C002", "Bram", health=70)

aria.take_damage(30)
aria.heal(10)
bram.rename("Bram the Wise")

print(aria)
print(bram)
