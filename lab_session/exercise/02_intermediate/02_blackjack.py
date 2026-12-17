import random

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]


class Card:
    def __init__(self, rank: str, suit: str):
        self.rank = rank
        self.suit = suit

    def points(self) -> int:
        """TODO: Return 11 for A, 10 for J, Q, and K, and the number for the rest"""

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"


class Deck:
    def __init__(self):
        """TODO: Create one Card per suit and rank (52 cards), then shuffle them"""

    def draw(self) -> Card:
        """TODO: Remove and return the top card"""


class Hand:
    def __init__(self):
        self.cards = []

    def add(self, card: Card):
        """TODO: Add card to the hand"""

    @property
    def value(self) -> int:
        """TODO: Return the total points

        An A counts as 1 instead of 11 whenever 11 would push the total over 21
        Examples: A + K = 21, A + A = 12, A + 9 + 5 = 15
        """

    @property
    def is_bust(self) -> bool:
        """TODO: Return True if value is over 21"""

    @property
    def is_blackjack(self) -> bool:
        """TODO: Return True for exactly two cards worth 21"""

    def __str__(self) -> str:
        """TODO: Return "A of Spades, K of Hearts (21)" """


def player_turn(deck: Deck, hand: Hand):
    """TODO: Show the hand and ask "Hit or stand? (h/s): " until the player stands or reaches 21

    h draws a card, s stops, anything else prints "Type h or s"
    """


def dealer_turn(deck: Deck, hand: Hand):
    """TODO: Draw until the dealer has at least 17, then show the dealer's hand"""


def decide(player: Hand, dealer: Hand) -> str:
    """TODO: Return "win", "lose", or "push" (a tie) for the player"""


def play_round() -> str:
    """TODO: Play one round and return "win", "lose", or "push"

    Deal two cards each and show only the dealer's first card
    A blackjack ends the round at once; both having one is a push
    Run the player's turn; a bust loses before the dealer plays
    Run the dealer's turn, then decide
    """


def main():
    """TODO: Keep playing rounds while the player answers y to "Play again? (y/n): "

    After each round, print the result and "Wins 1 · Losses 0 · Pushes 0"
    """


if __name__ == "__main__":
    main()

# Challenge: Start with 100 chips and ask for a bet each round
# Challenge: Let the player double down on their first two cards
