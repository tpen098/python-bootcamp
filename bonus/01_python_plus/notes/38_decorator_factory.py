def repeat(times):
    def decorator(function):
        def wrapper(name):
            return function(name) * times

        return wrapper

    return decorator


@repeat(3)
def greeting(name):
    return f"Hello, {name}! "


print(greeting("Ana"))
