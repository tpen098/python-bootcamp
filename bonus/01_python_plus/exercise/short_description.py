from functools import singledispatch


@singledispatch
def summarize(data):
    print("Value:", data)


# TODO: For a str, print how many characters and words it has
# TODO: For a list, print the first and last item
# TODO: For a dict, print how many keys it has

summarize(3.14)
summarize("I like Python")
summarize([90, 85, 72])
summarize({"name": "Ana", "city": "Cebu"})
