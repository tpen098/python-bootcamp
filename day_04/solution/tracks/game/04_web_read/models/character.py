"""Characters, their health and energy, and their skills."""

from abc import ABC, abstractmethod
from datetime import datetime

from models.exceptions import InsufficientEnergyError


class Character(ABC):
    """A character with a fixed ID, health, and energy for skills."""

    def __init__(self, character_id: str, name: str, health: int = 100, energy: int = 50) -> None:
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
        self.history = []

    @property
    def health(self) -> int:
        return self._health

    @property
    def energy(self) -> int:
        return self._energy

    def record(self, action: str) -> None:
        """Add a timestamped line to the history."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{timestamp} {action}")

    def rename(self, new_name: str) -> None:
        """Change the name. The ID never changes."""
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def heal(self, amount: int) -> None:
        """Add health, up to max_health."""
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._health = min(self._health + amount, self.max_health)
        self.record(f"Healed {amount}")

    def take_damage(self, amount: int) -> None:
        """Remove health, down to 0."""
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._health = max(self._health - amount, 0)
        self.record(f"Took {amount} damage")

    def rest(self) -> None:
        """Refill energy."""
        self._energy = self.max_energy
        self.record("Rested")

    def spend_energy(self, cost: int) -> None:
        """Use energy, or raise InsufficientEnergyError if there is too little."""
        if cost > self._energy:
            raise InsufficientEnergyError(f"Needs {cost} energy but has {self._energy}")

        self._energy -= cost

    @abstractmethod
    def use_skill(self, target: "Character") -> str:
        """Use this character's skill on a target and describe what happened."""
        pass

    def __str__(self) -> str:
        return f"{self.character_id} {self.name} ({self._health} HP)"


class Knight(Character):
    """A character whose Power Strike deals 25 damage for 20 energy."""

    def use_skill(self, target: Character) -> str:
        self.spend_energy(20)
        target.take_damage(25)
        return f"{self.name} uses Power Strike on {target.name} for 25 damage"


class Mage(Character):
    """A character with less health and more energy whose Fireball deals 40 damage."""

    def __init__(self, character_id: str, name: str, health: int = 70, energy: int = 80) -> None:
        super().__init__(character_id, name, health, energy)

    def use_skill(self, target: Character) -> str:
        self.spend_energy(35)
        target.take_damage(40)
        return f"{self.name} casts Fireball on {target.name} for 40 damage"
