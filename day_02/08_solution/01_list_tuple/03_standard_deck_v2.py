ranks = ('A', '2', '3', '4', '5', '6', '7',
         '8', '9', '10', 'J', 'Q', 'K')
suits = ("Hearts", "Diamonds", "Clubs", "Spades")
cards = []

# Create every possible pairing of ranks and suits
#   And add it to the empty list of cards
for suit in suits:
    for rank in ranks:
        cards.append(f"{rank} of {suit}")

print(cards)
