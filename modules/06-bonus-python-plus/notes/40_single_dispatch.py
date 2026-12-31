from functools import singledispatch


@singledispatch
def describe(data):
    return f"Something else: {data}"


@describe.register
def _(data: str):
    return f"Text with {len(data)} characters"


@describe.register
def _(data: list):
    return f"List with {len(data)} items"


print(describe("Python"))
print(describe([1, 2, 3]))
print(describe(3.14))
