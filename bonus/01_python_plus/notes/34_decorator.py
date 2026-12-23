def announce(function):
    def wrapper():
        print("Before the function runs...")
        function()
        print("After the function runs...")

    return wrapper


@announce
def say_hello():
    print("Hello World")


say_hello()
