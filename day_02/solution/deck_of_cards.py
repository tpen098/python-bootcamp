import random


def create_deck():
    """Return a list of 52 strings containing a standard deck"""
    ranks = ("A", "2", "3", "4", "5", "6", "7",
             "8", "9", "10", "J", "Q", "K")
    suits = ("Hearts", "Diamonds", "Clubs", "Spades")
    return [f"{rank} of {suit}" for suit in suits for rank in ranks]


def draw_top(deck):
    """Remove and return one card from the start of the deck"""
    return deck.pop(0)


def draw_bottom(deck):
    """Remove and return one card from the end of the deck"""
    return deck.pop(-1)


def draw_random(deck):
    """Remove and return one random card from the deck"""
    drawn = random.choice(deck)
    deck.remove(drawn)
    return drawn


def show(deck):
    """Print all cards in deck"""
    print("Deck:", ", ".join(deck))


deck = create_deck()
print(draw_top(deck))
print(draw_bottom(deck))
print(draw_random(deck))
print(len(deck))
