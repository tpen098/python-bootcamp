DECKS_FILE = Path(__file__).parent / "decks.json"
PROGRESS_FILE = Path(__file__).parent / "flashcard_progress.json"


def load_json(path: Path, default: dict) -> dict:
    """TODO: Return the JSON saved at path, or default if the file doesn't exist yet"""


def save_json(path: Path, data: dict):
    """TODO: Save data to path as JSON"""


class Decks:
    def __init__(self, decks: dict):
        self.decks = decks

    def get(self, deck_id: str) -> dict:
        """TODO: Return the deck, or raise ValueError("There is no deck called str")"""

    def add_card(self, deck_id: str, front: str, back: str):
        """TODO: Add {"front": front, "back": back} to the deck's cards, without extra spaces

        Raise ValueError("A card needs a front and a back") when either is empty
        Raise ValueError("Python keywords already has a card for def") when the deck has that front, in any case
        """


class Progress:
    def __init__(self, results: dict):
        self.results = results

    def result(self, deck_id: str, front: str) -> dict:
        """TODO: Return {"right": 2, "wrong": 1} for a card, or {"right": 0, "wrong": 0} for one never studied

        results looks like {"keywords": {"def": {"right": 2, "wrong": 1}}}
        """

    def record(self, deck_id: str, front: str, correct: bool):
        """TODO: Add 1 to the card's right or wrong count, creating the deck and card entries if needed"""

    def needs_practice(self, deck_id: str, front: str) -> bool:
        """TODO: Return True if the card has been missed more times than it was right"""

    def deck_score(self, deck_id: str) -> str:
        """TODO: Return "75% right" for all the deck's answers together, or "Not studied yet" when it has no answers"""


class Study:
    def __init__(self, progress: Progress):
        self.progress = progress
        self.deck_id = None
        self.cards = []
        self.index = 0
        self.right = 0
        self.showing_back = False

    def start(self, deck_id: str, cards: list[dict]):
        """TODO: Start studying a deck

        Shuffle the cards that need practice and put them first, then the rest shuffled
        Set index and right back to 0 and show the front
        """

    @property
    def active(self) -> bool:
        """TODO: Return True once a deck has been started"""

    @property
    def finished(self) -> bool:
        """TODO: Return True once every card has been marked"""

    @property
    def current(self) -> dict:
        """TODO: Return the card at index"""

    def flip(self):
        """TODO: Show the back of the card"""

    def mark(self, correct: bool):
        """TODO: Record the answer in progress, count it if right, then move to the front of the next card"""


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
# TODO: Load decks from DECKS_FILE and progress from PROGRESS_FILE, starting from {} when a file is missing
# TODO: Make a Study called study that records into progress


@app.get("/")
def home():
    # TODO: Show index.html with the decks and progress
    pass


@app.post("/cards")
def add_card():
    # TODO: Add the card from the form's deck, front, and back fields, save the decks, then go back to "/"
    # TODO: Show index.html with the error message when add_card raises ValueError
    pass


@app.post("/decks/<deck_id>/study")
def start_study(deck_id):
    # TODO: Start studying the deck's cards, then go to "/study". Go back to "/" if the deck doesn't exist
    pass


@app.get("/study")
def show_card():
    # TODO: Go back to "/" when no deck has been started, otherwise show study.html with study and the deck's title
    pass


# TODO: POST "/study/flip" flips the card, then goes back to "/study"

# TODO: POST "/study/mark" marks the card right when the form's result is "right", saves the progress, then goes back to "/study"
# TODO: Only mark a card after showing its answer, so a double click cannot score the next card
# TODO: Skip flipping and marking when the deck is finished, so a refreshed page can't go past the last card


if __name__ == "__main__":
    app.run(debug=True)

# Challenge: Add a form that creates a new deck
# Challenge: Show each card's right and wrong counts on a deck page at "/decks/<deck_id>"
