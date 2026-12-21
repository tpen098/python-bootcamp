from models.character import Knight, Mage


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
