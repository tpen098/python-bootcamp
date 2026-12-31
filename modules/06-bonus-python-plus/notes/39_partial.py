from functools import partial


def multiply(x, y):
    return x * y


double = partial(multiply, y=2)
triple = partial(multiply, y=3)

print(double(100))
print(triple(20))
