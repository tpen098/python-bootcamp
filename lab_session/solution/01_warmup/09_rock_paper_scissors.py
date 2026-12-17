import random

from guizero import App, Box, PushButton, Text

CHOICES = ["Rock", "Paper", "Scissors"]
BEATS = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}
MESSAGES = {"win": "You win!", "lose": "You lose!", "draw": "It's a draw"}
COLORS = {"win": "#15803d", "lose": "#b91c1c", "draw": "#475569"}

score = {"win": 0, "lose": 0, "draw": 0}


def decide(player: str, computer: str) -> str:
    """Return "win", "lose", or "draw" from the player's side"""
    if player == computer:
        return "draw"
    if BEATS[player] == computer:
        return "win"
    return "lose"


def play(player: str):
    computer = random.choice(CHOICES)
    outcome = decide(player, computer)

    result_text.value = f"You: {player} · Computer: {computer} · {MESSAGES[outcome]}"
    result_text.text_color = COLORS[outcome]

    score[outcome] += 1
    show_score()


def show_score():
    score_text.value = f"Wins {score['win']} · Losses {score['lose']} · Draws {score['draw']}"


def reset():
    for outcome in score:
        score[outcome] = 0

    result_text.value = ""
    show_score()


app = App(title="Rock Paper Scissors", width=380, height=240, bg="#f1f5f9")

Text(app, text="Pick your move", size=14, font="Arial", bold=True)
moves = Box(app)
for choice in CHOICES:
    button = PushButton(moves, text=choice, command=play, args=[choice], align="left")
    button.bg = "#2563eb"
    button.text_color = "white"

result_text = Text(app, text="", font="Arial")
score_text = Text(app, text="Wins 0 · Losses 0 · Draws 0", font="Arial")
PushButton(app, text="Reset", command=reset)

app.display()
