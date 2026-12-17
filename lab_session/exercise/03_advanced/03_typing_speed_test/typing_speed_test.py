import json
import random
import time
from pathlib import Path

from guizero import App, PushButton, Text, TextBox

SCORES_FILE = Path(__file__).parent / "high_scores.json"
SENTENCES = [
    "The quick brown fox jumps over the lazy dog.",
    "A function should do one thing and do it well.",
    "Every loop needs a way to stop.",
    "Read the error message before you change the code.",
    "Small steps make big programs easier to build.",
    "Python counts from zero, not from one.",
    "Name your variables so the next reader understands them.",
    "Test the edge cases before you call it done.",
]


def words_per_minute(typed: str, seconds: float) -> float:
    """TODO: Return the typing speed, rounded to 1 decimal place

    A word counts as 5 characters, so 50 characters in 30 seconds is 10 words in half a minute, or 20.0
    """


def accuracy(target: str, typed: str) -> float:
    """TODO: Return the percent of letters typed correctly, rounded to 1 decimal place

    Compare the two strings letter by letter, then divide by the longer length so missing letters count as wrong
    """


def add_score(scores: list[dict], wpm: float, percent: float):
    """TODO: Insert {"wpm": wpm, "accuracy": percent} into scores, fastest first, and keep only the top 5"""


def load_scores(path: Path) -> list[dict]:
    """TODO: Return the scores saved at path, or an empty list if the file doesn't exist yet"""


def save_scores(path: Path, scores: list[dict]):
    """TODO: Save scores to path as JSON"""


class TypingTest:
    def __init__(self, sentences: list[str]):
        self.sentences = sentences
        self.sentence = ""
        self.start_time = None
        self.new_sentence()

    def new_sentence(self):
        """TODO: Pick a random sentence that isn't the current one, and clear start_time"""

    def start(self):
        """TODO: Save time.time() in start_time, but only the first time it's called for a sentence"""

    @property
    def started(self) -> bool:
        """TODO: Return True once start_time is set"""

    def finish(self, typed: str) -> tuple[float, float]:
        """TODO: Work out the seconds since start_time, clear start_time, and return (words per minute, accuracy)"""


print(words_per_minute("a" * 50, 30))  # 20.0
print(accuracy("hello world", "hello world"))  # 100.0
print(accuracy("hello world", "hellp world"))  # 90.9
print(accuracy("hello world", "hello"))  # 45.5
check_scores = [{"wpm": 50, "accuracy": 99}, {"wpm": 30, "accuracy": 95}]
add_score(check_scores, 40, 97)
print(check_scores)
# [{'wpm': 50, 'accuracy': 99}, {'wpm': 40, 'accuracy': 97}, {'wpm': 30, 'accuracy': 95}]


test = TypingTest(SENTENCES)
scores = load_scores(SCORES_FILE)


def show_scores():
    # TODO: Show "High scores" followed by one line per score in high_scores, like:
    # TODO: 1. 52.3 wpm · 96.4%
    pass


def show_sentence():
    # TODO: Show the test's sentence, clear and enable entry, and enable done_button
    # TODO: Show "The timer starts when you type" in result
    pass


def key_typed():
    # TODO: Start the test. entry calls this every time a key is typed
    pass


def finish():
    # TODO: Show "Type the sentence first" if the test hasn't started or entry is empty
    # TODO: Otherwise finish the test, add and save the score, and show "52.3 words per minute · 96.4% accuracy"
    # TODO: Disable entry and done_button, then show the scores
    pass


def next_sentence():
    # TODO: Pick a new sentence and show it
    pass


app = App(title="Typing Speed Test", width=560, height=380, bg="#f1f5f9")

sentence = Text(app, text="", size=14, font="Arial", bold=True, width="fill")
entry = TextBox(app, width=50, command=key_typed)
result = Text(app, text="", font="Arial", color="#64748b")
done_button = PushButton(app, text="Done", command=finish)
PushButton(app, text="New sentence", command=next_sentence)
high_scores = Text(app, text="", font="Arial")

show_sentence()
show_scores()
app.display()

# Challenge: Turn each letter's color red or green as the student types
# Challenge: Ask for a name and save it with each high score
