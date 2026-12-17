import json
import random
from pathlib import Path

from guizero import App, Box, PushButton, Text

QUESTIONS_FILE = Path(__file__).parent / "questions.json"
BEST_FILE = Path(__file__).parent / "best_score.json"


class Quiz:
    def __init__(self, questions: list[dict]):
        self.questions = questions
        self.restart()

    def restart(self):
        """TODO: Shuffle the questions and set index and score back to 0"""

    @property
    def current(self) -> dict:
        """TODO: Return the question at index"""

    @property
    def finished(self) -> bool:
        """TODO: Return True once every question has been answered"""

    def answer(self, choice: str) -> bool:
        """TODO: Return True if choice matches the current answer, add 1 to score if so, then move to the next question"""


def load_questions(path: Path) -> list[dict]:
    """TODO: Return the list of questions in the JSON file at path"""


def load_best(path: Path) -> int:
    """TODO: Return the saved best score, or 0 if the file doesn't exist yet"""


def save_best(path: Path, score: int):
    """TODO: Save {"best": score} to path"""


quiz = Quiz(load_questions(QUESTIONS_FILE))


def show_question():
    # TODO: Show "Question 1 of 10" in progress and the question text in question
    # TODO: Put the four choices on choice_buttons and enable them
    # TODO: Clear feedback and disable next_button
    pass


def choose(number: int):
    # TODO: Answer with the text of choice_buttons[number]
    # TODO: Show "Correct!" in green, or "The answer was str" in red
    # TODO: Disable the choice buttons and enable next_button
    pass


def next_question():
    # TODO: Show the next question, or when the quiz is finished:
    # TODO: Save the higher of the old best and this score, show "You scored 7 out of 10 · Best 8", and show play_again
    pass


def restart():
    # TODO: Restart the quiz, hide play_again, and show the first question
    pass


app = App(title="Quiz Game", width=420, height=360, bg="#f1f5f9")

progress = Text(app, text="", font="Arial", color="#64748b")
question = Text(app, text="", size=14, font="Arial", bold=True, width="fill")
choices = Box(app)
choice_buttons = [PushButton(choices, text="", width=24, command=choose, args=[number]) for number in range(4)]
feedback = Text(app, text="", font="Arial")
next_button = PushButton(app, text="Next", command=next_question)
play_again = PushButton(app, text="Play again", command=restart, visible=False)

show_question()
app.display()

# Challenge: Add your own questions to questions.json
# Challenge: Shuffle the order of the choices too
