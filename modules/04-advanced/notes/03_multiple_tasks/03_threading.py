from concurrent.futures import ThreadPoolExecutor
from time import perf_counter

import requests


def process(task):
    requests.get("https://httpbin.org/delay/2", timeout=10)
    return task


tasks = [1, 2, 3, 4]
start = perf_counter()

with ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(process, tasks))

print(results)
print(f"Took {perf_counter() - start:.2f} s")
