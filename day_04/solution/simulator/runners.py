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
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(process, tasks))


def run_processes(tasks, workers):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(process, tasks))
