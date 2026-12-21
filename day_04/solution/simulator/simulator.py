"""Task Processing Simulator. Run this file; write your code in runners.py.

The window, its drawing, and the messages between workers and the window
are ready for you. You do not need to change this file.
"""
import multiprocessing
import os
import queue
import threading
from time import perf_counter

from guizero import App, Box, CheckBox, Combo, Drawing, PushButton, Text

import runners
from work import Task

HEADER = "#1e3a5f"
BLUE = "#2563eb"
GREEN = "#16a34a"
RED = "#dc2626"
TRACK = "#e2e8f0"
INK = "#1f2937"
MUTED = "#64748b"

ROW_HEIGHT = 40
BAR_LEFT = 100
BAR_WIDTH = 460

APPROACHES = {
    "Sequential": "run_sequential",
    "Threaded": "run_threaded",
    "Processes": "run_processes",
}
APPROACH_COLORS = {"Sequential": MUTED, "Threaded": BLUE, "Processes": GREEN}


class TaskRow:
    def __init__(self, number):
        self.number = number
        self.state = "Waiting"
        self.progress = 0.0
        self.worker = ""


class Simulator:
    def __init__(self, manager):
        self.manager = manager
        self.events = manager.Queue()
        self.results = queue.Queue()
        self.rows = []
        self.workers = {}
        self.runner_thread = None
        self.running = False
        self.started_at = 0.0
        self.compare_times = {}

        self.app = App(title="Task Processing Simulator", width=900, height=540, bg="#f8fafc")
        self.app.when_closed = self.close
        Text(
            self.app, text="Task Processing Simulator", size=18, bold=True,
            color="white", bg=HEADER, width="fill", height=2,
        )
        Box(self.app, width="fill", height=10)

        controls = Box(self.app, layout="grid")
        Text(controls, text="Tasks", grid=[0, 0])
        self.task_count = Combo(controls, options=["4", "8"], selected="4", grid=[1, 0], command=self.reset)
        Text(controls, text="   Workers", grid=[2, 0])
        self.worker_count = Combo(controls, options=["1", "2", "4", "8"], selected="2", grid=[3, 0])
        Text(controls, text="   Task type", grid=[4, 0])
        self.task_kind = Combo(controls, options=["Waiting", "Calculation"], grid=[5, 0], command=self.reset)
        Text(controls, text="   ", grid=[6, 0])
        self.fail_box = CheckBox(controls, text="Task 3 fails", grid=[7, 0])

        Box(self.app, width="fill", height=6)
        self.board = Drawing(self.app, width=860, height=4 * ROW_HEIGHT + 10)
        self.board.bg = "white"

        status = Box(self.app, layout="grid")
        self.elapsed_text = Text(status, text="Elapsed  0.00 s", size=14, grid=[0, 0], width=24)
        self.completed_text = Text(status, text="Completed  0 / 4", size=14, grid=[1, 0], width=20)

        buttons = Box(self.app, layout="grid")
        self.buttons = []
        for column, name in enumerate(APPROACHES):
            self.buttons.append(self.button(buttons, name, lambda name=name: self.start(name), column))
        self.buttons.append(self.button(buttons, "Compare", self.compare, 3, color=HEADER))
        self.buttons.append(self.button(buttons, "Reset", self.reset, 4, color=RED))

        Box(self.app, width="fill", height=6)
        self.chart = Drawing(self.app, width=860, height=120)
        self.chart.bg = "white"

        self.reset()
        self.app.repeat(50, self.poll)

    def button(self, master, text, command, column, color=BLUE):
        button = PushButton(master, text=text, command=command, grid=[column, 0], width=10)
        button.bg = color
        button.text_color = "white"
        return button

    def run(self):
        self.app.display()

    def close(self):
        if self.running:
            self.app.warn("Still running", "Close the window after this run finishes.")
            return
        self.app.destroy()

    def reset(self):
        if self.running:
            return
        self.rows = [TaskRow(number) for number in range(1, int(self.task_count.value) + 1)]
        self.workers = {}
        self.compare_times = {}
        self.elapsed_text.value = "Elapsed  0.00 s"
        self.resize()
        self.draw_board()
        self.draw_chart()

    def resize(self):
        self.board.height = len(self.rows) * ROW_HEIGHT + 10
        self.app.height = 370 + len(self.rows) * ROW_HEIGHT

    def new_tasks(self):
        self.rows = [TaskRow(number) for number in range(1, int(self.task_count.value) + 1)]
        self.workers = {}
        fail = self.fail_box.value == 1
        return [
            Task(row.number, self.task_kind.value, self.events, fail=fail and row.number == 3)
            for row in self.rows
        ]

    def set_running(self, running):
        self.running = running
        for button in self.buttons:
            if running:
                button.disable()
            else:
                button.enable()

    def start(self, name):
        if self.running:
            return
        self.compare_times = {}
        self.draw_chart()
        self.launch([name])

    def compare(self):
        if self.running:
            return
        self.compare_times = {}
        self.draw_chart()
        self.launch(list(APPROACHES))

    def launch(self, names):
        self.started_at = perf_counter()
        self.set_running(True)
        self.drain_events()
        workers = int(self.worker_count.value)
        self.runner_thread = threading.Thread(target=self.work, args=(names, workers), daemon=True)
        self.runner_thread.start()

    def work(self, names, workers):
        all_results = []

        for name in names:
            tasks = self.new_tasks()
            self.results.put(("begin", name, None))
            run = getattr(runners, APPROACHES[name])

            try:
                outcome = runners.measure(run, tasks, workers)
            except Exception as error:
                self.results.put(("error", name, f"{type(error).__name__}: {error}"))
                return

            if outcome is None:
                self.results.put(("missing", name, "measure() returned nothing. Write it in runners.py first."))
                return

            results, seconds = outcome
            if results is None:
                function = APPROACHES[name]
                self.results.put(("missing", name, f"{function}() returned nothing. Write it in runners.py first."))
                return

            all_results.append(list(results))
            self.results.put(("finish", name, seconds))

        if len(all_results) > 1:
            same = all(results == all_results[0] for results in all_results)
            self.results.put(("compared", None, same))
        self.results.put(("idle", None, None))

    def drain_events(self):
        try:
            while True:
                self.events.get_nowait()
        except queue.Empty:
            pass

    def worker_label(self, worker):
        pid, thread_id = worker
        if worker not in self.workers:
            if pid != os.getpid():
                kind = "Process"
            elif thread_id == self.runner_thread.ident:
                kind = "Same thread"
            else:
                kind = "Thread"
            count = sum(1 for label in self.workers.values() if label.startswith(kind)) + 1
            self.workers[worker] = kind if kind == "Same thread" else f"{kind} {count}"
        return self.workers[worker]

    def poll(self):
        changed = False

        try:
            while True:
                kind, number, value = self.events.get_nowait()
                row = self.rows[number - 1]
                if kind == "start":
                    row.state = "Running"
                    row.worker = self.worker_label(value)
                elif kind == "progress":
                    row.progress = value
                elif kind == "done":
                    row.state = "Done"
                    row.progress = 1.0
                elif kind == "failed":
                    row.state = "Failed"
                changed = True
        except (queue.Empty, IndexError):
            pass

        try:
            while True:
                kind, name, value = self.results.get_nowait()
                self.handle_result(kind, name, value)
                changed = True
        except queue.Empty:
            pass

        if self.running:
            seconds = perf_counter() - self.started_at
            self.elapsed_text.value = f"Elapsed  {seconds:.2f} s"
        if changed:
            self.draw_board()

    def handle_result(self, kind, name, value):
        if kind == "begin":
            self.started_at = perf_counter()
            self.draw_board()
        elif kind == "finish":
            self.compare_times[name] = value
            self.elapsed_text.value = f"Elapsed  {value:.2f} s  (measured)"
            self.draw_chart()
        elif kind == "compared":
            message = "All three gave the same results." if value else "The results are different!"
            self.chart.text(600, 90, message, color=INK, size=11)
        elif kind == "idle":
            self.set_running(False)
        elif kind in ("error", "missing"):
            self.set_running(False)
            self.elapsed_text.value = "Elapsed  0.00 s"
            self.app.error(f"{name} run stopped", value)

    def draw_board(self):
        self.board.clear()
        for index, row in enumerate(self.rows):
            top = 10 + index * ROW_HEIGHT
            self.board.text(16, top + 4, f"Task {row.number}", color=INK, size=13)
            self.board.rectangle(BAR_LEFT, top + 4, BAR_LEFT + BAR_WIDTH, top + 26, color=TRACK)
            if row.progress > 0:
                color = {"Done": GREEN, "Failed": RED}.get(row.state, BLUE)
                right = BAR_LEFT + int(BAR_WIDTH * row.progress)
                self.board.rectangle(BAR_LEFT, top + 4, right, top + 26, color=color)
            self.board.text(BAR_LEFT + BAR_WIDTH + 18, top + 4, row.state, color=INK, size=13)
            self.board.text(BAR_LEFT + BAR_WIDTH + 110, top + 4, row.worker, color=MUTED, size=13)
        done = sum(1 for row in self.rows if row.state == "Done")
        self.completed_text.value = f"Completed  {done} / {len(self.rows)}"

    def draw_chart(self):
        self.chart.clear()
        if not self.compare_times:
            self.chart.text(16, 48, "Measured times appear here after each run.", color=MUTED, size=12)
            return
        longest = max(self.compare_times.values())
        for index, (name, seconds) in enumerate(self.compare_times.items()):
            top = 10 + index * 34
            self.chart.text(16, top + 2, name, color=INK, size=12)
            width = max(4, int(400 * seconds / longest))
            self.chart.rectangle(BAR_LEFT + 20, top + 2, BAR_LEFT + 20 + width, top + 24, color=APPROACH_COLORS[name])
            self.chart.text(BAR_LEFT + 30 + width, top + 2, f"{seconds:.2f} s", color=INK, size=12)


def main():
    multiprocessing.set_start_method("spawn")
    with multiprocessing.Manager() as manager:
        simulator = Simulator(manager)
        simulator.run()


if __name__ == "__main__":
    main()
