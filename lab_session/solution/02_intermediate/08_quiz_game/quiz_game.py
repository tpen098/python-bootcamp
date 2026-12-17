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
        random.shuffle(self.questions)
        self.index = 0
        self.score = 0

    @property
    def current(self) -> dict:
        return self.questions[self.index]

    @property
    def finished(self) -> bool:
        return self.index == len(self.questions)

    def answer(self, choice: str) -> bool:
        correct = choice == self.current["answer"]

        if correct:
            self.score += 1

        self.index += 1
        return correct


def load_questions(path: Path) -> list[dict]:
    with open(path) as file:
        return json.load(file)


def load_best(path: Path) -> int:
    if not path.exists():
        return 0

    with open(path) as file:
        return json.load(file)["best"]


def save_best(path: Path, score: int):
    with open(path, "w") as file:
        json.dump({"best": score}, file)


quiz = Quiz(load_questions(QUESTIONS_FILE))


def show_question():
    progress.value = f"Question {quiz.index + 1} of {len(quiz.questions)}"
    question.value = quiz.current["question"]

    for button, choice in zip(choice_buttons, quiz.current["choices"]):
        button.text = choice
        button.enable()

    feedback.value = ""
    next_button.disable()


def choose(number: int):
    choice = choice_buttons[number].text
    answer = quiz.current["answer"]

    if quiz.answer(choice):
        feedback.value = "Correct!"
        feedback.text_color = "#15803d"
    else:
        feedback.value = f"The answer was {answer}"
        feedback.text_color = "#b91c1c"

    for button in choice_buttons:
        button.disable()
    next_button.enable()


def next_question():
    if not quiz.finished:
        show_question()
        return

    best = max(load_best(BEST_FILE), quiz.score)
    save_best(BEST_FILE, best)

    progress.value = "Done!"
    question.value = f"You scored {quiz.score} out of {len(quiz.questions)} · Best {best}"
    feedback.value = ""
    next_button.disable()
    play_again.visible = True


def restart():
    quiz.restart()
    play_again.visible = False
    show_question()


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
