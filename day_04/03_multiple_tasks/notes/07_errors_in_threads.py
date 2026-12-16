from concurrent.futures import ThreadPoolExecutor
from time import sleep


def process(task):
    sleep(1)

    if task == 3:
        raise ValueError("Task 3 failed")

    return task


with ThreadPoolExecutor(max_workers=4) as pool:
    results = pool.map(process, [1, 2, 3, 4])

    try:
        for result in results:
            print("Finished", result)
    except ValueError as error:
        print("Stopped:", error)
