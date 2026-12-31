from functools import cache


@cache
def calculate(limit):
    total = 0
    for number in range(limit):
        total += number * number
    return total


results = [calculate(5_000_000) for _ in range(4)]
print(len(results), "results")
print(calculate.cache_info().hits, "hits")
