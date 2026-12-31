from itertools import accumulate

print(list(accumulate([1, 2, 3, 4])))
print(list(accumulate([3, 1, 4, 2, 5], max)))
