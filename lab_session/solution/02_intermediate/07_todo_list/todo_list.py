import json
from pathlib import Path

SAVE_FILE = Path(__file__).parent / "todo.json"
HELP = "Commands: add <task>, done <number>, delete <number>, quit"


class Task:
    def __init__(self, title: str, done: bool = False):
        self.title = title
        self.done = done

    def to_dict(self) -> dict:
        return {"title": self.title, "done": self.done}

    def __str__(self) -> str:
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"


class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title: str):
        if not title.strip():
            raise ValueError("A task needs a title")

        self.tasks.append(Task(title.strip()))

    def get(self, number: int) -> Task:
        if not 1 <= number <= len(self.tasks):
            raise ValueError(f"There is no task {number}")

        return self.tasks[number - 1]

    def finish(self, number: int):
        self.get(number).done = True

    def delete(self, number: int):
        self.tasks.remove(self.get(number))

    def save(self, path: Path):
        with open(path, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def load(self, path: Path):
        if not path.exists():
            return

        with open(path) as file:
            self.tasks = [Task(item["title"], item["done"]) for item in json.load(file)]


def show(todo: TodoList):
    if not todo.tasks:
        print("Nothing to do!")

    for number, task in enumerate(todo.tasks, start=1):
        print(f"{number}. {task}")


def run_command(todo: TodoList, command: str) -> bool:
    """Run one command and return False when the user quits"""
    parts = command.strip().split(" ", 1)
    action = parts[0]
    rest = parts[1] if len(parts) > 1 else ""

    if action == "quit":
        return False
    if action == "add":
        todo.add(rest)
    elif action in ["done", "delete"]:
        if not rest.isdecimal():
            raise ValueError(f"Type a task number after {action}")
        if action == "done":
            todo.finish(int(rest))
        else:
            todo.delete(int(rest))
    else:
        raise ValueError(HELP)

    return True


def main():
    todo = TodoList()
    todo.load(SAVE_FILE)
    print(HELP)

    while True:
        print()
        show(todo)

        try:
            if not run_command(todo, input("> ")):
                break
        except ValueError as error:
            print(error)
            continue

        todo.save(SAVE_FILE)

    print("Bye!")


if __name__ == "__main__":
    main()
