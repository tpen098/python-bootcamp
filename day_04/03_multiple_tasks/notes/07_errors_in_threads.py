from concurrent.futures import ThreadPoolExecutor

import requests


def process(task):
    requests.get("https://httpbin.org/delay/1", timeout=10)
    if task == 3:
        raise ValueError("Task 3 failed")
    return task


with ThreadPoolExecutor(max_workers=4) as pool:
    try:
        for result in pool.map(process, [1, 2, 3, 4]):
            print("Finished", result)
    except ValueError as error:
        print("Stopped:", error)
