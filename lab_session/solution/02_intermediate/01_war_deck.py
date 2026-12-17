import random

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
MAX_ROUNDS = 1000


class Card:
    def __init__(self, suit: str, rank: str):
        self.suit = suit
        self.rank = rank

    def value(self) -> int:
        return RANKS.index(self.rank) + 2

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"


class Deck:
    def __init__(self):
        self.cards = [Card(suit, rank) for suit in SUITS for rank in RANKS]

    def shuffle(self):
        random.shuffle(self.cards)

    def split(self) -> tuple[list[Card], list[Card]]:
        half = len(self.cards) // 2
        return self.cards[:half], self.cards[half:]


def play_round(pile1: list[Card], pile2: list[Card]) -> int:
    """Play one round and return the winner (1 or 2), who takes every card on the table"""
    table = []

    while True:
        if not pile1:
            pile2.extend(table)
            return 2
        if not pile2:
            pile1.extend(table)
            return 1

        card1 = pile1.pop(0)
        card2 = pile2.pop(0)
        table.extend([card1, card2])
        print(f"  Player 1: {card1}  ·  Player 2: {card2}")

        if card1.value() > card2.value():
            random.shuffle(table)
            pile1.extend(table)
            return 1
        if card2.value() > card1.value():
            random.shuffle(table)
            pile2.extend(table)
            return 2

        print("  War!")
        for pile in [pile1, pile2]:
            for _ in range(3):
                if len(pile) > 1:
                    table.append(pile.pop(0))


def play_game(pile1: list[Card], pile2: list[Card]):
    auto = False
    rounds = 0

    while pile1 and pile2 and rounds < MAX_ROUNDS:
        if not auto:
            choice = input("Press Enter to flip, or type a to play the rest: ").strip().lower()
            auto = choice == "a"

        rounds += 1
        print(f"Round {rounds}")
        winner = play_round(pile1, pile2)
        print(f"  Player {winner} takes the cards · Player 1: {len(pile1)} · Player 2: {len(pile2)}")

    if not pile2:
        print(f"Player 1 wins after {rounds} rounds!")
    elif not pile1:
        print(f"Player 2 wins after {rounds} rounds!")
    elif len(pile1) == len(pile2):
        print(f"Draw after {rounds} rounds! Both players have {len(pile1)} cards.")
    else:
        leader = "Player 1" if len(pile1) > len(pile2) else "Player 2"
        print(f"No winner after {MAX_ROUNDS} rounds; {leader} has more cards")


def main():
    deck = Deck()
    deck.shuffle()
    pile1, pile2 = deck.split()
    play_game(pile1, pile2)


if __name__ == "__main__":
    main()
