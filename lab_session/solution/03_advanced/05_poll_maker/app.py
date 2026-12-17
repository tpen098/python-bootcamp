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
        name = name.strip()

        if not name:
            raise ValueError("Type your name to vote")

        if option not in self.options:
            raise ValueError("Pick one of the options")

        for voter in self.votes:
            if voter.lower() == name.lower():
                raise ValueError(f"{name} already voted")

        self.votes[name] = option

    def count(self, option: str) -> int:
        total = 0

        for choice in self.votes.values():
            if choice == option:
                total += 1

        return total

    @property
    def total(self) -> int:
        return len(self.votes)

    def percent(self, option: str) -> int:
        if self.total == 0:
            return 0

        return round(self.count(option) / self.total * 100)

    def to_dict(self) -> dict:
        return {"question": self.question, "options": self.options, "votes": self.votes}


class Polls:
    def __init__(self, polls: list[Poll]):
        self.polls = polls

    def create(self, question: str, options_text: str) -> int:
        question = question.strip()
        options = []

        for line in options_text.splitlines():
            option = line.strip()
            taken = [existing.lower() for existing in options]

            if option and option.lower() not in taken:
                options.append(option)

        if not question:
            raise ValueError("Type a question")

        if len(options) < 2:
            raise ValueError("A poll needs at least 2 different options")

        self.polls.append(Poll(question, options))
        return len(self.polls)

    def get(self, number: str) -> Poll:
        if not number.isdecimal() or not 1 <= int(number) <= len(self.polls):
            raise ValueError(f"There is no poll {number}")

        return self.polls[int(number) - 1]


def load_polls(path: Path) -> Polls:
    if not path.exists():
        return Polls([])

    with open(path) as file:
        data = json.load(file)

    return Polls([Poll(poll["question"], poll["options"], poll["votes"]) for poll in data])


def save_polls(path: Path, polls: Polls):
    with open(path, "w") as file:
        json.dump([poll.to_dict() for poll in polls.polls], file, indent=4)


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
    try:
        number = polls.create(request.form["question"], request.form["options"])
    except ValueError as error:
        return render_template("index.html", polls=polls.polls, error=error, form=request.form)

    save_polls(POLLS_FILE, polls)
    return redirect(f"/polls/{number}")


@app.get("/polls/<number>")
def show_poll(number):
    try:
        poll = polls.get(number)
    except ValueError:
        return redirect("/")

    return render_template("poll.html", poll=poll, number=number)


@app.post("/polls/<number>/vote")
def vote(number):
    try:
        poll = polls.get(number)
    except ValueError:
        return redirect("/")

    try:
        poll.vote(request.form.get("name", ""), request.form.get("option", ""))
    except ValueError as error:
        return render_template("poll.html", poll=poll, number=number, error=error)

    save_polls(POLLS_FILE, polls)
    return redirect(f"/polls/{number}")


if __name__ == "__main__":
    app.run(debug=True)
