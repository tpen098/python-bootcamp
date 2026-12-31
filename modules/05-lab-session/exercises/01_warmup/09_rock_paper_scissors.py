import random

from guizero import App, Box, PushButton, Text

CHOICES = ["Rock", "Paper", "Scissors"]
BEATS = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}
MESSAGES = {"win": "You win!", "lose": "You lose!", "draw": "It's a draw"}
COLORS = {"win": "#15803d", "lose": "#b91c1c", "draw": "#475569"}

# TODO: Make a score dict that counts "win", "lose", and "draw", starting at 0


def decide(player, computer):
    """Return "win", "lose", or "draw" from the player's side"""
    pass


def play(player):
    # TODO: Pick the computer's move with random.choice(CHOICES)
    # TODO: Show "You: Rock · Computer: Scissors · You win!" in result_text, using MESSAGES and COLORS
    # TODO: Add one to the matching count in score, then call show_score()
    pass


def show_score():
    # TODO: Show "Wins 1 · Losses 0 · Draws 2" in score_text
    pass


def reset():
    # TODO: Set every count in score back to 0, clear result_text, then call show_score()
    pass


app = App(title="Rock Paper Scissors", width=380, height=240, bg="#f1f5f9")

Text(app, text="Pick your move", size=14, font="Arial", bold=True)
moves = Box(app)
# TODO: Add one PushButton per choice inside moves, side by side (align="left")
# TODO: Each button runs play with its own choice (command=play, args=[choice])

result_text = Text(app, text="", font="Arial")
score_text = Text(app, text="Wins 0 · Losses 0 · Draws 0", font="Arial")
# TODO: Add a Reset button that runs reset

app.display()
