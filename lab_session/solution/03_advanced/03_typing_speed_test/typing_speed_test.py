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
    words = len(typed) / 5
    return round(words / (seconds / 60), 1)


def accuracy(target: str, typed: str) -> float:
    correct = 0

    for target_letter, typed_letter in zip(target, typed):
        if target_letter == typed_letter:
            correct += 1

    return round(correct / max(len(target), len(typed)) * 100, 1)


def add_score(scores: list[dict], wpm: float, percent: float):
    position = 0

    while position < len(scores) and scores[position]["wpm"] >= wpm:
        position += 1

    scores.insert(position, {"wpm": wpm, "accuracy": percent})

    while len(scores) > 5:
        scores.pop()


def load_scores(path: Path) -> list[dict]:
    if not path.exists():
        return []

    with open(path) as file:
        return json.load(file)


def save_scores(path: Path, scores: list[dict]):
    with open(path, "w") as file:
        json.dump(scores, file, indent=4)


class TypingTest:
    def __init__(self, sentences: list[str]):
        self.sentences = sentences
        self.sentence = ""
        self.start_time = None
        self.new_sentence()

    def new_sentence(self):
        choices = [sentence for sentence in self.sentences if sentence != self.sentence]
        self.sentence = random.choice(choices)
        self.start_time = None

    def start(self):
        if self.start_time is None:
            self.start_time = time.time()

    @property
    def started(self) -> bool:
        return self.start_time is not None

    def finish(self, typed: str) -> tuple[float, float]:
        seconds = time.time() - self.start_time
        self.start_time = None
        return words_per_minute(typed, seconds), accuracy(self.sentence, typed)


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
    lines = ["High scores"]

    for number, score in enumerate(scores, start=1):
        lines.append(f"{number}. {score['wpm']} wpm · {score['accuracy']}%")

    high_scores.value = "\n".join(lines)


def show_sentence():
    sentence.value = test.sentence
    entry.value = ""
    entry.enable()
    result.value = "The timer starts when you type"
    done_button.enable()


def key_typed():
    test.start()


def finish():
    typed = entry.value.strip()

    if not test.started or not typed:
        result.value = "Type the sentence first"
        return

    wpm, percent = test.finish(typed)
    add_score(scores, wpm, percent)
    save_scores(SCORES_FILE, scores)

    result.value = f"{wpm} words per minute · {percent}% accuracy"
    entry.disable()
    done_button.disable()
    show_scores()


def next_sentence():
    test.new_sentence()
    show_sentence()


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
