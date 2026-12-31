def squared(x):
    return x ** 2


numbers = [1, 2, 3, 4, 5]
print(list(map(squared, numbers)))
print(list(map(lambda x: x ** 2, numbers)))
