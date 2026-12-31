from time import perf_counter

import requests


def process(task):
    requests.get("https://httpbin.org/delay/2", timeout=10)
    return task


tasks = [1, 2, 3, 4]
start = perf_counter()

for task in tasks:
    process(task)

print(f"Took {perf_counter() - start:.2f} s")
