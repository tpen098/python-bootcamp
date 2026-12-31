def shout(function):
    def wrapper():
        original = function()
        return original.upper() + "!"

    return wrapper


@shout
def message():
    return "Good morning"


print(message())
