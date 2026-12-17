from time import perf_counter, sleep


def process(task):
    sleep(2)
    return task


start = perf_counter()
process(1)
end = perf_counter()

print(f"Took {end - start:.2f} s")
