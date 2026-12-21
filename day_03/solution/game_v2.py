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

    def use_skill(self, target):
        raise NotImplementedError()

    def __str__(self):
        return f"{self.character_id} {self.name} ({self.health} HP)"


class Knight(Character):
    def use_skill(self, target):
        self.energy -= 20
        target.take_damage(25)
        return f"{self.name} uses Power Strike on {target.name} for 25 damage"


class Mage(Character):
    def __init__(self, character_id, name, health=70, energy=80):
        super().__init__(character_id, name, health, energy)

    def use_skill(self, target):
        self.energy -= 35
        target.take_damage(40)
        return f"{self.name} casts Fireball on {target.name} for 40 damage"


aria = Knight("C001", "Aria")
bram = Mage("C002", "Bram")

print(aria.use_skill(bram))
print(bram.use_skill(aria))
print(aria)
print(bram)
