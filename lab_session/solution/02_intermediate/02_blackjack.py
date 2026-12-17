import random

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]


class Card:
    def __init__(self, rank: str, suit: str):
        self.rank = rank
        self.suit = suit

    def points(self) -> int:
        if self.rank == "A":
            return 11
        if self.rank in ["J", "Q", "K"]:
            return 10
        return int(self.rank)

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"


class Deck:
    def __init__(self):
        self.cards = [Card(rank, suit) for suit in SUITS for rank in RANKS]
        random.shuffle(self.cards)

    def draw(self) -> Card:
        return self.cards.pop()


class Hand:
    def __init__(self):
        self.cards = []

    def add(self, card: Card):
        self.cards.append(card)

    @property
    def value(self) -> int:
        total = sum(card.points() for card in self.cards)
        aces = sum(1 for card in self.cards if card.rank == "A")

        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total

    @property
    def is_bust(self) -> bool:
        return self.value > 21

    @property
    def is_blackjack(self) -> bool:
        return len(self.cards) == 2 and self.value == 21

    def __str__(self) -> str:
        cards = ", ".join(str(card) for card in self.cards)
        return f"{cards} ({self.value})"


def player_turn(deck: Deck, hand: Hand):
    while hand.value < 21:
        print("Your hand:", hand)
        choice = input("Hit or stand? (h/s): ").strip().lower()

        if choice == "h":
            hand.add(deck.draw())
        elif choice == "s":
            return
        else:
            print("Type h or s")

    print("Your hand:", hand)


def dealer_turn(deck: Deck, hand: Hand):
    while hand.value < 17:
        hand.add(deck.draw())

    print("Dealer's hand:", hand)


def decide(player: Hand, dealer: Hand) -> str:
    if player.is_bust:
        return "lose"
    if dealer.is_bust or player.value > dealer.value:
        return "win"
    if player.value < dealer.value:
        return "lose"
    return "push"


def play_round() -> str:
    deck = Deck()
    player = Hand()
    dealer = Hand()

    for _ in range(2):
        player.add(deck.draw())
        dealer.add(deck.draw())

    print("Dealer shows:", dealer.cards[0])

    if player.is_blackjack or dealer.is_blackjack:
        print("Your hand:", player)
        print("Dealer's hand:", dealer)
        if player.is_blackjack and dealer.is_blackjack:
            return "push"
        return "win" if player.is_blackjack else "lose"

    player_turn(deck, player)

    if player.is_bust:
        print("Bust!")
        return "lose"

    dealer_turn(deck, dealer)
    return decide(player, dealer)


def main():
    messages = {"win": "You win!", "lose": "Dealer wins", "push": "Push, it's a tie"}
    score = {"win": 0, "lose": 0, "push": 0}

    while True:
        outcome = play_round()
        score[outcome] += 1
        print(messages[outcome])
        print(f"Wins {score['win']} · Losses {score['lose']} · Pushes {score['push']}")

        if input("Play again? (y/n): ").strip().lower() != "y":
            break
        print()


if __name__ == "__main__":
    main()
