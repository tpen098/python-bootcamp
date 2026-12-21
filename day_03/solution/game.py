class Character:
    def __init__(self, character_id, name, health=100, energy=50):
        self.character_id = character_id
        self.name = name
        self.health = health
        self.energy = energy
        self.max_energy = energy

    def heal(self, amount):
        self.health += amount

    def take_damage(self, amount):
        self.health -= amount

    def rest(self):
        self.energy = self.max_energy

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def __str__(self):
        return f"{self.character_id} {self.name} ({self.health} HP)"


aria = Character("C001", "Aria")
bram = Character("C002", "Bram", health=70)

aria.take_damage(30)
aria.heal(10)
bram.rename("Bram the Wise")

print(aria)
print(bram)
