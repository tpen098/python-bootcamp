"""Characters, their health and energy, and their skills."""

from abc import ABC, abstractmethod

from models.exceptions import InsufficientEnergyError, NegativeAmountError


class Character(ABC):
    """A character with an ID, health, and energy for skills."""

    def __init__(self, character_id: str, name: str, health: int = 100, energy: int = 50) -> None:
        if health < 0 or energy < 0:
            raise NegativeAmountError("Health and energy cannot be negative")

        self.character_id = character_id
        self.name = name
        self._health = health
        self._energy = energy

    @property
    def health(self) -> int:
        return self._health

    @property
    def energy(self) -> int:
        return self._energy

    def heal(self, amount: int) -> None:
        """Add health."""
        if amount < 0:
            raise NegativeAmountError("Amount cannot be negative")

        self._health += amount

    def take_damage(self, amount: int) -> None:
        """Remove health, down to 0."""
        if amount < 0:
            raise NegativeAmountError("Amount cannot be negative")

        self._health = max(self._health - amount, 0)

    def rest(self) -> None:
        """Add 10 energy."""
        self._energy += 10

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
    """A character whose skill deals 25 damage for 20 energy."""

    def use_skill(self, target: Character) -> str:
        self.spend_energy(20)
        target.take_damage(25)
        return f"{self.name} attacks {target.name} for 25 damage"


class Mage(Character):
    """A character with less health and more energy whose skill deals 40 damage."""

    def __init__(self, character_id: str, name: str, health: int = 70, energy: int = 80) -> None:
        super().__init__(character_id, name, health, energy)

    def use_skill(self, target: Character) -> str:
        self.spend_energy(35)
        target.take_damage(40)
        return f"{self.name} attacks {target.name} for 40 damage"
