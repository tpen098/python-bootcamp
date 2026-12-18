import random

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
KINDS = {"Clubs": "monster", "Spades": "monster", "Diamonds": "weapon", "Hearts": "potion"}
MAX_HEALTH = 20

"""
Rules:
The dungeon is a deck without the red J, Q, K, and A (44 cards)
Clubs and Spades are monsters, Diamonds are weapons, Hearts are potions; J = 11, Q = 12, K = 13, A = 14
Each room has 4 cards. Face 3 of them one at a time; the last one stays for the next room
You may run from a room before facing any card: its cards go to the bottom of the dungeon. You can't run twice in a row
A weapon replaces the one you hold. A potion heals its value up to 20, but only the first potion in a room works
A monster hits for its value. With a weapon, it hits for its value minus the weapon's, never below 0
After a weapon slays a monster, it only works on monsters of that value or lower
You win by facing every card, and lose when your health reaches 0
"""


class Card:
    def __init__(self, rank: str, suit: str):
        self.rank = rank
        self.suit = suit

    @property
    def value(self) -> int:
        return RANKS.index(self.rank) + 2

    @property
    def kind(self) -> str:
        return KINDS[self.suit]

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit} ({self.kind} {self.value})"


def build_dungeon() -> list[Card]:
    dungeon = []

    for suit in SUITS:
        for rank in RANKS:
            red = suit in ["Hearts", "Diamonds"]
            if red and rank in ["J", "Q", "K", "A"]:
                continue
            dungeon.append(Card(rank, suit))

    random.shuffle(dungeon)
    return dungeon


class Player:
    def __init__(self):
        self.health = MAX_HEALTH
        self.weapon = None
        self.last_slain = None

    def heal(self, amount: int):
        self.health = min(self.health + amount, MAX_HEALTH)

    def equip(self, weapon: Card):
        self.weapon = weapon
        self.last_slain = None

    def can_use_weapon(self, monster: Card) -> bool:
        if self.weapon is None:
            return False
        return self.last_slain is None or monster.value <= self.last_slain

    def fight(self, monster: Card, use_weapon: bool) -> int:
        if use_weapon:
            damage = max(monster.value - self.weapon.value, 0)
            self.last_slain = monster.value
        else:
            damage = monster.value

        self.health -= damage
        return damage


class Game:
    def __init__(self):
        self.dungeon = build_dungeon()
        self.room = []
        self.player = Player()
        self.faced = 0
        self.potion_used = False
        self.ran_last_room = False
        self.fill_room()

    def fill_room(self):
        while len(self.room) < 4 and self.dungeon:
            self.room.append(self.dungeon.pop(0))

        self.faced = 0
        self.potion_used = False

    def run(self):
        if self.faced > 0:
            raise ValueError("You can only run before facing a card")
        if self.ran_last_room:
            raise ValueError("You can't run from two rooms in a row")

        self.dungeon.extend(self.room)
        self.room = []
        self.fill_room()
        self.ran_last_room = True

    def face(self, index: int, use_weapon: bool = False) -> str:
        card = self.room.pop(index)
        self.faced += 1

        if card.kind == "weapon":
            self.player.equip(card)
            message = f"You equip the {card}"
        elif card.kind == "potion" and self.potion_used:
            message = f"The {card} fizzles: one potion per room"
        elif card.kind == "potion":
            self.player.heal(card.value)
            self.potion_used = True
            message = f"You drink the {card}"
        else:
            damage = self.player.fight(card, use_weapon)
            message = f"You fight the {card} and take {damage} damage"

        if self.faced == 3 or not self.room:
            self.ran_last_room = False
            self.fill_room()

        return message

    @property
    def over(self) -> bool:
        return self.player.health <= 0 or not self.room

    def score(self) -> int:
        if self.player.health > 0:
            return self.player.health

        remaining = self.dungeon + self.room
        return self.player.health - sum(card.value for card in remaining if card.kind == "monster")


def show(game: Game):
    player = game.player
    weapon = "none" if player.weapon is None else str(player.weapon)
    if player.last_slain is not None:
        weapon += f", last slew {player.last_slain}"

    print(f"\nHealth {player.health}/{MAX_HEALTH} · Weapon: {weapon} · Cards left: {len(game.dungeon)}")
    for number, card in enumerate(game.room, start=1):
        print(f"  {number}. {card}")


def take_turn(game: Game):
    choice = input("Pick a card, or r to run: ").strip().lower()

    if choice == "r":
        game.run()
        print("You run to another room")
        return

    if not choice.isdecimal() or not 1 <= int(choice) <= len(game.room):
        raise ValueError(f"Type a number from 1 to {len(game.room)}, or r")

    index = int(choice) - 1
    card = game.room[index]
    use_weapon = False

    if card.kind == "monster" and game.player.can_use_weapon(card):
        use_weapon = input("Fight with your weapon? (y/n): ").strip().lower() == "y"

    print(game.face(index, use_weapon))


def main():
    game = Game()

    while not game.over:
        show(game)
        try:
            take_turn(game)
        except ValueError as error:
            print(error)

    if game.player.health > 0:
        print(f"\nYou cleared the dungeon! Score: {game.score()}")
    else:
        print(f"\nYou died in the dungeon. Score: {game.score()}")


if __name__ == "__main__":
    main()
