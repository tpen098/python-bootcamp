import json
import random
from pathlib import Path

from flask import Flask, redirect, render_template, request

DECKS_FILE = Path(__file__).parent / "decks.json"
PROGRESS_FILE = Path(__file__).parent / "flashcard_progress.json"


def load_json(path: Path, default: dict) -> dict:
    if not path.exists():
        return default

    with open(path) as file:
        return json.load(file)


def save_json(path: Path, data: dict):
    with open(path, "w") as file:
        json.dump(data, file, indent=4)


class Decks:
    def __init__(self, decks: dict):
        self.decks = decks

    def get(self, deck_id: str) -> dict:
        if deck_id not in self.decks:
            raise ValueError(f"There is no deck called {deck_id}")

        return self.decks[deck_id]

    def add_card(self, deck_id: str, front: str, back: str):
        deck = self.get(deck_id)
        front = front.strip()
        back = back.strip()

        if not front or not back:
            raise ValueError("A card needs a front and a back")

        for card in deck["cards"]:
            if card["front"].lower() == front.lower():
                raise ValueError(f"{deck['title']} already has a card for {front}")

        deck["cards"].append({"front": front, "back": back})


class Progress:
    def __init__(self, results: dict):
        self.results = results

    def result(self, deck_id: str, front: str) -> dict:
        if deck_id in self.results and front in self.results[deck_id]:
            return self.results[deck_id][front]

        return {"right": 0, "wrong": 0}

    def record(self, deck_id: str, front: str, correct: bool):
        if deck_id not in self.results:
            self.results[deck_id] = {}

        if front not in self.results[deck_id]:
            self.results[deck_id][front] = {"right": 0, "wrong": 0}

        if correct:
            self.results[deck_id][front]["right"] += 1
        else:
            self.results[deck_id][front]["wrong"] += 1

    def needs_practice(self, deck_id: str, front: str) -> bool:
        result = self.result(deck_id, front)
        return result["wrong"] > result["right"]

    def deck_score(self, deck_id: str) -> str:
        right = 0
        total = 0

        for counts in self.results.get(deck_id, {}).values():
            right += counts["right"]
            total += counts["right"] + counts["wrong"]

        if total == 0:
            return "Not studied yet"

        return f"{round(right / total * 100)}% right"


class Study:
    def __init__(self, progress: Progress):
        self.progress = progress
        self.deck_id = None
        self.cards = []
        self.index = 0
        self.right = 0
        self.showing_back = False

    def start(self, deck_id: str, cards: list[dict]):
        practice = []
        others = []

        for card in cards:
            if self.progress.needs_practice(deck_id, card["front"]):
                practice.append(card)
            else:
                others.append(card)

        random.shuffle(practice)
        random.shuffle(others)

        self.deck_id = deck_id
        self.cards = practice + others
        self.index = 0
        self.right = 0
        self.showing_back = False

    @property
    def active(self) -> bool:
        return self.deck_id is not None

    @property
    def finished(self) -> bool:
        return self.index == len(self.cards)

    @property
    def current(self) -> dict:
        return self.cards[self.index]

    def flip(self):
        self.showing_back = True

    def mark(self, correct: bool):
        self.progress.record(self.deck_id, self.current["front"], correct)

        if correct:
            self.right += 1

        self.index += 1
        self.showing_back = False


check_progress = Progress({})
check_progress.record("keywords", "def", False)
check_progress.record("keywords", "def", False)
check_progress.record("keywords", "for", True)
print(check_progress.result("keywords", "def"))  # {'right': 0, 'wrong': 2}
print(check_progress.needs_practice("keywords", "def"), check_progress.needs_practice("keywords", "for"))  # True False
print(check_progress.deck_score("keywords"), "·", check_progress.deck_score("errors"))  # 33% right · Not studied yet
check_study = Study(check_progress)
check_study.start("keywords", [{"front": "for", "back": ""}, {"front": "def", "back": ""}])
print(check_study.current["front"])  # def


app = Flask(__name__)
decks = Decks(load_json(DECKS_FILE, {}))
progress = Progress(load_json(PROGRESS_FILE, {}))
study = Study(progress)


@app.get("/")
def home():
    return render_template("index.html", decks=decks.decks, progress=progress)


@app.post("/cards")
def add_card():
    try:
        decks.add_card(request.form["deck"], request.form["front"], request.form["back"])
    except ValueError as error:
        return render_template("index.html", decks=decks.decks, progress=progress, error=error)

    save_json(DECKS_FILE, decks.decks)
    return redirect("/")


@app.post("/decks/<deck_id>/study")
def start_study(deck_id):
    try:
        deck = decks.get(deck_id)
    except ValueError:
        return redirect("/")

    study.start(deck_id, deck["cards"])
    return redirect("/study")


@app.get("/study")
def show_card():
    if not study.active:
        return redirect("/")

    return render_template("study.html", study=study, title=decks.get(study.deck_id)["title"])


@app.post("/study/flip")
def flip_card():
    if study.active and not study.finished:
        study.flip()

    return redirect("/study")


@app.post("/study/mark")
def mark_card():
    result = request.form.get("result")
    if study.active and not study.finished and study.showing_back and result in ("right", "wrong"):
        study.mark(result == "right")
        save_json(PROGRESS_FILE, progress.results)

    return redirect("/study")


if __name__ == "__main__":
    app.run(debug=True)
