SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
MAX_ROUNDS = 1000


class Card:
    def __init__(self, suit: str, rank: str):
        self.suit = suit
        self.rank = rank

    def value(self) -> int:
        """TODO: Return 2 to 10 for number cards, J = 11, Q = 12, K = 13, A = 14"""

    def __str__(self) -> str:
        """TODO: Return text such as "9 of Clubs" for printing"""


class Deck:
    def __init__(self):
        """TODO: Create one Card for every suit and rank (52 cards)"""

    def shuffle(self):
        """TODO: Shuffle the cards"""

    def split(self) -> tuple[list[Card], list[Card]]:
        """TODO: Return the two halves of the cards, one pile per player"""


def play_round(pile1: list[Card], pile2: list[Card]) -> int:
    """TODO: Play one round and return the winner (1 or 2), who takes every card on the table

    Each player flips the top card of their pile onto the table
    The higher card wins, and the winner adds the table's cards to the bottom of their pile
    Shuffle the table's cards first, or some games repeat the same rounds forever
    A tie starts a war: each player puts up to 3 more cards face down (always keeping one to flip), then both flip again
    A player who runs out of cards during a war loses the round
    """


def play_game(pile1: list[Card], pile2: list[Card]):
    """TODO: Play rounds until one pile is empty or MAX_ROUNDS is reached

    Before each round, ask "Press Enter to flip, or type a to play the rest: " (stop asking after a)
    After each round, print "Player 1 takes the cards · Player 1: 28 · Player 2: 24"
    Finish with "Player 1 wins after 213 rounds!"
    At the round limit, report a draw for equal piles or say who has more cards
    """


def main():
    """TODO: Shuffle a new deck, split it into two piles, and play the game"""


if __name__ == "__main__":
    main()

"""
Example:
Press Enter to flip, or type a to play the rest:
Round 1
  Player 1: 9 of Clubs  ·  Player 2: 4 of Hearts
  Player 1 takes the cards · Player 1: 27 · Player 2: 25
Press Enter to flip, or type a to play the rest:
Round 2
  Player 1: J of Spades  ·  Player 2: J of Diamonds
  War!
  Player 1: 3 of Hearts  ·  Player 2: 8 of Clubs
  Player 2 takes the cards · Player 1: 22 · Player 2: 30
"""

# Challenge: Show how many wars happened and the longest war
