from time import perf_counter


def calculate(limit):
    total = 0
    for number in range(limit):
        total += number * number
    return total


inputs = [5_000_000] * 4
start = perf_counter()

for limit in inputs:
    calculate(limit)

print(f"Took {perf_counter() - start:.2f} s")
