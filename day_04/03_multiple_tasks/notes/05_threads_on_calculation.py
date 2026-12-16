from concurrent.futures import ThreadPoolExecutor
from time import perf_counter


def calculate(limit):
    total = 0

    for number in range(limit):
        total += number * number

    return total


inputs = [5_000_000] * 4
start = perf_counter()

with ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(calculate, inputs))

print(len(results), "results")
print(f"Elapsed: {perf_counter() - start:.2f} seconds")
