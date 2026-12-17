import json
from pathlib import Path

from flask import Flask, redirect, render_template, request

POLLS_FILE = Path(__file__).parent / "polls.json"


class Poll:
    def __init__(self, question: str, options: list[str], votes: dict = None):
        self.question = question
        self.options = options
        self.votes = votes if votes is not None else {}

    def vote(self, name: str, option: str):
        """TODO: Save the vote in votes as name: option, without extra spaces in the name

        Raise ValueError("Type your name to vote") when the name is empty
        Raise ValueError("Pick one of the options") when the option isn't one of the poll's options
        Raise ValueError("Ana already voted") when the name has voted before, in any case
        """

    def count(self, option: str) -> int:
        """TODO: Return how many votes the option has"""

    @property
    def total(self) -> int:
        """TODO: Return how many people have voted"""

    def percent(self, option: str) -> int:
        """TODO: Return the option's share of the votes as a whole number, or 0 before anyone votes"""

    def to_dict(self) -> dict:
        """TODO: Return {"question": ..., "options": ..., "votes": ...} for saving"""


class Polls:
    def __init__(self, polls: list[Poll]):
        self.polls = polls

    def create(self, question: str, options_text: str) -> int:
        """TODO: Add a new poll and return its number, counting from 1

        options_text has one option per line. Skip blank lines and repeats, in any case
        Raise ValueError("Type a question") or ValueError("A poll needs at least 2 different options")
        """

    def get(self, number: str) -> Poll:
        """TODO: Return the poll with this number, or raise ValueError("There is no poll 9")

        number comes from the address, so it's a string that might not even be a number
        """


def load_polls(path: Path) -> Polls:
    """TODO: Return the polls saved at path as Poll objects, or an empty Polls if the file doesn't exist yet"""


def save_polls(path: Path, polls: Polls):
    """TODO: Save every poll's to_dict() to path as a JSON list"""


check_polls = Polls([])
number = check_polls.create("Best snack while coding?", "Coffee\nchips\n\nChips\nFruit")
check_poll = check_polls.get(str(number))
print(number, check_poll.options)  # 1 ['Coffee', 'chips', 'Fruit']
check_poll.vote("Ana", "Coffee")
check_poll.vote("Ben", "Fruit")
check_poll.vote("Cy", "Coffee")
print(check_poll.count("Coffee"), check_poll.total, check_poll.percent("Coffee"))  # 2 3 67

for bad_vote in [("ana", "Fruit"), ("", "Fruit"), ("Dee", "Tea")]:
    try:
        check_poll.vote(bad_vote[0], bad_vote[1])
    except ValueError as error:
        print(error)  # ana already voted, Type your name to vote, Pick one of the options


app = Flask(__name__)
polls = load_polls(POLLS_FILE)


@app.get("/")
def home():
    return render_template("index.html", polls=polls.polls)


@app.post("/polls")
def create_poll():
    # TODO: Create a poll from the form's question and options, save the polls, then go to its page
    # TODO: Show index.html with the error message and form=request.form when create raises ValueError
    pass


@app.get("/polls/<number>")
def show_poll(number):
    # TODO: Show poll.html with the poll and its number, or go back to "/" if there's no such poll
    pass


# TODO: POST "/polls/<number>/vote" votes with the form's name and option, saves the polls, then goes back to the poll's page
# TODO: Show poll.html with the error message when vote raises ValueError
# TODO: Use request.form.get("option", "") because the form leaves out option when nothing is picked


if __name__ == "__main__":
    app.run(debug=True)

# Challenge: Show the winning option in bold, or "It's a tie" when the top options have the same count
# Challenge: Add a Close poll button that stops new votes
