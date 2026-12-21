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


def add_top(deck, other):
    """Add cards in other to the first parts of deck"""
    # Insert in order so the cards in other keep their order
    for index, card in enumerate(other):
        deck.insert(index, card)


def add_bottom(deck, other):
    """Add cards in other to the last parts of deck"""
    for card in other:
        deck.append(card)


def add_random(deck, other):
    """Add cards in other randomly to deck"""
    for card in other:
        index = random.randint(0, len(deck))
        deck.insert(index, card)


def load(filename):
    """Returns a list of cards loaded from a file"""
    with open(filename, "r") as file:
        return [line.strip() for line in file if line.strip()]


def save(deck, filename):
    """Saves a list of cards into a file (retrievable with load)"""
    with open(filename, "w") as file:
        for card in deck:
            file.write(card + "\n")


deck = create_deck()
drawn = [draw_top(deck), draw_bottom(deck), draw_random(deck)]
print(len(deck))

add_top(deck, drawn[:1])
add_bottom(deck, drawn[1:2])
add_random(deck, drawn[2:])
print(len(deck))

save(deck, "deck.txt")
print(load("deck.txt") == deck)
