from itertools import chain

numbers = [1, 2, 3]
letters = ["x", "y", "z"]
print(list(chain(numbers, letters)))

nested = [[1, 2], [3, 4], [5]]
print(list(chain.from_iterable(nested)))
