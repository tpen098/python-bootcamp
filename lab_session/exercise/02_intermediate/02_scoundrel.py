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
        """TODO: Return 2 to 10 for number cards, J = 11, Q = 12, K = 13, A = 14"""

    @property
    def kind(self) -> str:
        """TODO: Return "monster", "weapon", or "potion" from KINDS"""

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit} ({self.kind} {self.value})"


def build_dungeon() -> list[Card]:
    """TODO: Return the 44 dungeon cards, shuffled"""


class Player:
    def __init__(self):
        self.health = MAX_HEALTH
        self.weapon = None
        self.last_slain = None

    def heal(self, amount: int):
        """TODO: Add amount to health without going over MAX_HEALTH"""

    def equip(self, weapon: Card):
        """TODO: Hold the new weapon; it hasn't slain anything yet"""

    def can_use_weapon(self, monster: Card) -> bool:
        """TODO: Return True if a weapon is held and it hasn't slain a monster lower than this one"""

    def fight(self, monster: Card, use_weapon: bool) -> int:
        """TODO: Take the damage, remember the monster's value when the weapon was used, and return the damage"""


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
        """TODO: Deal from the dungeon until the room has 4 cards or the dungeon is empty, and start a fresh count"""

    def run(self):
        """TODO: Send the room's cards to the bottom of the dungeon and deal a new room

        Raise ValueError("You can only run before facing a card") or ValueError("You can't run from two rooms in a row")
        """

    def face(self, index: int, use_weapon: bool = False) -> str:
        """TODO: Take card index out of the room, apply it, and return a message such as:

        "You equip the 6 of Diamonds (weapon 6)"
        "You drink the 4 of Hearts (potion 4)"
        "The 9 of Hearts (potion 9) fizzles: one potion per room"
        "You fight the K of Clubs (monster 13) and take 7 damage"

        After 3 cards, or when the room is empty, deal the next room
        """

    @property
    def over(self) -> bool:
        """TODO: Return True when health reaches 0 or no cards are left to face"""

    def score(self) -> int:
        """TODO: Return the health left, or when dead, health minus every monster still in the dungeon and room"""


def show(game: Game):
    """TODO: Print the state and the room like this:

    Health 16/20 · Weapon: 6 of Diamonds (weapon 6), last slew 9 · Cards left: 37
      1. 2 of Spades (monster 2)
      2. K of Clubs (monster 13)
    """


def take_turn(game: Game):
    """TODO: Ask "Pick a card, or r to run: " and play the choice

    Raise ValueError("Type a number from 1 to 4, or r") for anything else
    Before a monster, ask "Fight with your weapon? (y/n): " only when the weapon can be used
    Print the message that face returns
    """


def main():
    """TODO: Show the game and take turns until it's over, printing any ValueError message

    Finish with "You cleared the dungeon! Score: 12" or "You died in the dungeon. Score: -87"
    """


if __name__ == "__main__":
    main()

# Challenge: When you clear the dungeon at full health and the last card was a potion, add its value to the score
