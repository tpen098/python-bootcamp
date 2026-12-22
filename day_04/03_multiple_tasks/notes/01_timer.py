from time import perf_counter

import requests


def process(task):
    requests.get("https://httpbin.org/delay/2", timeout=10)
    return task


start = perf_counter()
process(1)
end = perf_counter()

print(f"Took {end - start:.2f} s")
