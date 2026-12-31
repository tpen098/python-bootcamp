"""The work behind each task. You do not need to change this file."""
import os
import threading
from time import sleep

WAIT_SECONDS = 2
CALCULATION_LIMIT = 20_000_000
STEPS = 20


class TaskFailedError(RuntimeError):
    pass


class Task:
    def __init__(self, number, kind, events, fail=False):
        self.number = number
        self.kind = kind
        self.events = events
        self.fail = fail


def wait(task):
    for step in range(1, STEPS + 1):
        sleep(WAIT_SECONDS / STEPS)
        task.events.put(("progress", task.number, step / STEPS))

        if task.fail and step == STEPS // 2:
            raise TaskFailedError(f"Task {task.number} lost its connection")

    return task.number


def calculate(task):
    total = 0
    size = CALCULATION_LIMIT // STEPS

    for step in range(STEPS):
        for number in range(step * size, (step + 1) * size):
            total += number * number
        task.events.put(("progress", task.number, (step + 1) / STEPS))

        if task.fail and step == STEPS // 2:
            raise TaskFailedError(f"Task {task.number} ran out of memory")

    return total


def process(task):
    worker = (os.getpid(), threading.get_ident())
    task.events.put(("start", task.number, worker))

    try:
        if task.kind == "Calculation":
            result = calculate(task)
        else:
            result = wait(task)
    except TaskFailedError as error:
        task.events.put(("failed", task.number, str(error)))
        raise

    task.events.put(("done", task.number, result))
    return result
