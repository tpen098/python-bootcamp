from time import perf_counter, sleep


def process(task):
    sleep(2)
    return task


tasks = [1, 2, 3, 4]
start = perf_counter()

for task in tasks:
    process(task)

print(f"Took {perf_counter() - start:.2f} s")
