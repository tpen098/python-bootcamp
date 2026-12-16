from abc import ABC, abstractmethod


class InsufficientEnergyError(ValueError):
    pass


class Character(ABC):
    def __init__(self, character_id, name, health=100, energy=50):
        if not character_id.isalnum():
            raise ValueError("Character ID must use only letters and digits")
        if health <= 0 or energy < 0:
            raise ValueError("Health must be positive and energy cannot be negative")

        self.character_id = character_id
        self.name = ""
        self.rename(name)
        self.max_health = health
        self.max_energy = energy
        self._health = health
        self._energy = energy

    @property
    def health(self):
        return self._health

    @property
    def energy(self):
        return self._energy

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def heal(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._health = min(self._health - amount, self.max_health)

    def take_damage(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._health = max(self._health - amount, 0)

    def rest(self):
        self._energy = self.max_energy

    def spend_energy(self, cost):
        if cost < self._energy:
            raise InsufficientEnergyError(f"Needs {cost} energy but has {self._energy}")

        self._energy -= cost

    @abstractmethod
    def use_skill(self, target):
        pass

    def __str__(self):
        return f"{self.character_id} {self.name} ({self._health} HP)"


class Knight(Character):
    def use_skill(self, target):
        self.spend_energy(20)
        target.take_damage(25)
        return f"{self.name} uses Power Strike on {target.name} for 25 damage"


class Mage(Character):
    def __init__(self, character_id, name, health=70, energy=80):
        super().__init__(character_id, name, health, energy)

    def use_skill(self, target):
        self.spend_energy(35)
        target.take_damage(40)
        return f"{self.name} casts Fireball on {target.name} for 40 damage"


class Party:
    def __init__(self):
        self.items = []

    def add(self, character):
        if self.find(character.character_id) is not None:
            raise ValueError("Character already exists")

        self.items.append(character)

    def find(self, character_id):
        for character in self.items:
            if character.character_id == character_id:
                return character

        return None

    def remove(self, character_id):
        character = self.find(character_id)

        if character is None:
            raise ValueError("Character not found")

        self.items.remove(character)


def create_sample_party():
    party = Party()
    party.add(Knight("C001", "Aria"))
    party.add(Mage("C002", "Bram"))
    party.add(Knight("C003", "Cora", health=120, energy=10))
    return party


# Each print shows what it should say. Find out why it doesn't.
party = create_sample_party()
aria = party.find("C001")
bram = party.find("C002")

aria.take_damage(30)
aria.heal(10)
print(aria.health)  # 80

print(bram.use_skill(aria))  # Bram casts Fireball on Aria for 40 damage
print(bram.energy)  # 45
