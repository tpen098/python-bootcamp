import json
from pathlib import Path

SAVE_FILE = Path(__file__).parent / "todo.json"
HELP = "Commands: add <task>, done <number>, delete <number>, quit"


class Task:
    def __init__(self, title: str, done: bool = False):
        self.title = title
        self.done = done

    def to_dict(self) -> dict:
        """TODO: Return {"title": ..., "done": ...} so the task can be saved as JSON"""

    def __str__(self) -> str:
        """TODO: Return "[x] Buy milk" when done and "[ ] Buy milk" when not"""


class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title: str):
        """TODO: Add a new Task; raise ValueError("A task needs a title") for a blank title"""

    def get(self, number: int) -> Task:
        """TODO: Return task number (1 is the first); raise ValueError("There is no task 9") if it doesn't exist"""

    def finish(self, number: int):
        """TODO: Mark task number as done"""

    def delete(self, number: int):
        """TODO: Remove task number"""

    def save(self, path: Path):
        """TODO: Write every task to path as a JSON list of dicts"""

    def load(self, path: Path):
        """TODO: Read the tasks back from path; do nothing if the file doesn't exist yet"""


def show(todo: TodoList):
    """TODO: Print "1. [ ] Buy milk" for each task, or "Nothing to do!" when the list is empty"""


def run_command(todo: TodoList, command: str) -> bool:
    """TODO: Run one command and return False when the user quits

    "add Buy milk" adds a task, "done 2" finishes task 2, "delete 1" removes task 1
    Raise ValueError(HELP) for anything else, and ValueError("Type a task number after done") for "done abc"
    """


def main():
    """TODO: Load SAVE_FILE, print HELP, then loop: show the list and run the command typed after "> "

    Print the message of any ValueError and keep going
    Save after every command that worked, and print "Bye!" after quit
    """


if __name__ == "__main__":
    main()

"""
Example:
Commands: add <task>, done <number>, delete <number>, quit

Nothing to do!
> add Buy milk

1. [ ] Buy milk
> add Call Ana

1. [ ] Buy milk
2. [ ] Call Ana
> done 1

1. [x] Buy milk
2. [ ] Call Ana
> delete 3
There is no task 3

1. [x] Buy milk
2. [ ] Call Ana
> quit
Bye!
"""

# Challenge: Add "edit 2 New title" and "clear done" commands
