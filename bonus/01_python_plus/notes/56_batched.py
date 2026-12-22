from itertools import batched

numbers = range(10)
print(list(batched(numbers, 3)))
