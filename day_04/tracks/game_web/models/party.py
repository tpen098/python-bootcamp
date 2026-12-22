"""The party that keeps every character."""

from models.character import Character, Knight, Mage


class Party:
    """Keeps characters by ID and refuses duplicates."""

    def __init__(self) -> None:
        self.items = []

    def add(self, character: Character) -> None:
        """Add a character, or raise ValueError if the ID is taken."""
        if self.find(character.character_id) is not None:
            raise ValueError("Character already exists")

        self.items.append(character)

    def find(self, character_id: str) -> Character | None:
        """Return the character with this ID, or None."""
        for character in self.items:
            if character.character_id == character_id:
                return character

        return None

    def remove(self, character_id: str) -> None:
        """Remove a character, or raise ValueError if the ID is unknown."""
        character = self.find(character_id)

        if character is None:
            raise ValueError("Character not found")

        self.items.remove(character)


def create_sample_party() -> Party:
    party = Party()
    party.add(Knight("C001", "Aria"))
    party.add(Mage("C002", "Bram"))
    party.add(Knight("C003", "Cora", health=120, energy=10))
    return party
