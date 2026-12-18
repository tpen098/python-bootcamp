import random

from guizero import App, Box, PushButton, Text, TextBox

WORDS = [
    "apple", "brave", "chair", "crane", "dance", "eagle", "flame", "grape",
    "house", "knife", "lemon", "mango", "noble", "ocean", "piano", "queen",
    "river", "stone", "tiger", "water",
]
MAX_GUESSES = 6
COLORS = {"green": "#16a34a", "yellow": "#ca8a04", "grey": "#64748b"}
EMPTY_TILE = "#e2e8f0"


def score_guess(guess, secret):
    """TODO: Return a color for each of the 5 letters in guess

    "green": right letter in the right spot
    "yellow": the letter is in secret but in another spot
    "grey": the letter is not in secret, or every copy of it is already used
    """


print(score_guess("crane", "crane"))  # all green
print(score_guess("react", "crane"))  # ['yellow', 'yellow', 'green', 'yellow', 'grey']
print(score_guess("eerie", "there"))  # ['yellow', 'grey', 'yellow', 'grey', 'green']

# TODO: Make a game dict that holds a random secret word from WORDS and the current row, starting at 0


def submit_guess():
    # TODO: Read guess_box; show "Enter a 5-letter word" in message if it isn't 5 letters
    # TODO: Fill this row of tiles with the letters and their colors from score_guess
    # TODO: Move to the next row and clear guess_box
    # TODO: Show "Solved in 3!", "The word was CRANE", or "4 guesses left", and disable guess_button when the game ends
    pass


def new_game():
    # TODO: Pick a new secret, go back to row 0, blank every tile, and enable guess_button
    pass


app = App(title="Wordle", width=320, height=440, bg="#f8fafc")

board = Box(app, layout="grid")
tiles = []
for row in range(MAX_GUESSES):
    tiles.append([])
    for column in range(5):
        tile = Text(board, text="", grid=[column, row], width=3, size=20, font="Arial", bold=True)
        tile.bg = EMPTY_TILE
        tiles[row].append(tile)

guess_box = TextBox(app, width=12)
guess_button = PushButton(app, text="Guess", command=submit_guess)
message = Text(app, text=f"{MAX_GUESSES} guesses left", font="Arial")
# TODO: Add a New game button that runs new_game

app.display()

# Challenge: Only accept guesses found in a word list file
