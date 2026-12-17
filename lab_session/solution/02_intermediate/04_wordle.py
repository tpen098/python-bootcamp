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


def score_guess(guess: str, secret: str) -> list[str]:
    result = ["grey"] * 5
    unmatched = {}

    for i in range(5):
        if guess[i] == secret[i]:
            result[i] = "green"
        else:
            unmatched[secret[i]] = unmatched.get(secret[i], 0) + 1

    for i in range(5):
        letter = guess[i]
        if result[i] != "green" and unmatched.get(letter, 0) > 0:
            result[i] = "yellow"
            unmatched[letter] -= 1

    return result


print(score_guess("crane", "crane"))  # all green
print(score_guess("react", "crane"))  # ['yellow', 'yellow', 'green', 'yellow', 'grey']
print(score_guess("eerie", "there"))  # ['yellow', 'grey', 'yellow', 'grey', 'green']

game = {"secret": random.choice(WORDS), "row": 0}


def submit_guess():
    guess = guess_box.value.strip().lower()

    if len(guess) != 5 or not guess.isalpha():
        message.value = "Enter a 5-letter word"
        return

    colors = score_guess(guess, game["secret"])
    for column in range(5):
        tile = tiles[game["row"]][column]
        tile.value = guess[column].upper()
        tile.bg = COLORS[colors[column]]
        tile.text_color = "white"

    game["row"] += 1
    guess_box.clear()

    if guess == game["secret"]:
        message.value = f"Solved in {game['row']}!"
        guess_button.disable()
    elif game["row"] == MAX_GUESSES:
        message.value = f"The word was {game['secret'].upper()}"
        guess_button.disable()
    else:
        message.value = f"{MAX_GUESSES - game['row']} guesses left"


def new_game():
    game["secret"] = random.choice(WORDS)
    game["row"] = 0

    for row in tiles:
        for tile in row:
            tile.value = ""
            tile.bg = EMPTY_TILE

    message.value = f"{MAX_GUESSES} guesses left"
    guess_button.enable()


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
PushButton(app, text="New game", command=new_game)

app.display()
