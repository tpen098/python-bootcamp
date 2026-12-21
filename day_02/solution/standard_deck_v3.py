ranks = ('A', '2', '3', '4', '5', '6', '7',
         '8', '9', '10', 'J', 'Q', 'K')
suits = ("Hearts", "Diamonds", "Clubs", "Spades")
"""
Create a list of possible pairing of ranks and suits
A of Hearts
2 of Hearts
3 of Hearts
...
K of Hearts
A of Diamonds
2 of Diamonds
3 of Diamonds
...
"""

cards = [f"{rank} of {suit}" for suit in suits for rank in ranks]
print(cards)
