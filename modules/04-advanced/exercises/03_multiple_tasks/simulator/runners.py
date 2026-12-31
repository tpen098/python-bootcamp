from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from time import perf_counter

from work import process


def measure(run, tasks, workers):
    start = perf_counter()
    results = run(tasks, workers)
    end = perf_counter()
    return results, end - start


def run_sequential(tasks, workers):
    results = []

    for task in tasks:
        results.append(process(task))

    return results


def run_threaded(tasks, workers):
    # TODO: Map process over the tasks with a ThreadPoolExecutor of max_workers=workers
    # TODO: Return the results as a list, like run_sequential does
    pass


def run_processes(tasks, workers):
    # TODO: Do the same with a ProcessPoolExecutor
    pass
