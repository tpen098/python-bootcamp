def is_even(x):
    return x % 2 == 0


numbers = [1, 2, 3, 4, 5]
print(list(filter(is_even, numbers)))
print(list(filter(lambda x: x % 2 == 0, numbers)))
