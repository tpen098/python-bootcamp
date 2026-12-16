from time import perf_counter


def calculate(limit):
    total = 0

    for number in range(limit):
        total += number * number

    return total


inputs = [5_000_000] * 4
start = perf_counter()

results = [calculate(limit) for limit in inputs]

print(len(results), "results")
print(f"Elapsed: {perf_counter() - start:.2f} seconds")
