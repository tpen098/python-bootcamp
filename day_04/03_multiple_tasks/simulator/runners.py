from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from time import perf_counter

from work import process


def measure(run, tasks, workers):
    # TODO: Start a timer with perf_counter()
    # TODO: Call run(tasks, workers) and keep its results
    # TODO: Return the results and the seconds that passed
    pass


def run_sequential(tasks, workers):
    # TODO: Call process(task) for each task, one after another
    # TODO: Return the results as a list. workers is not needed here
    pass


def run_threaded(tasks, workers):
    # TODO: Map process over the tasks with a ThreadPoolExecutor of max_workers=workers
    # TODO: Return the results as a list
    pass


def run_processes(tasks, workers):
    # TODO: Do the same with a ProcessPoolExecutor
    pass
