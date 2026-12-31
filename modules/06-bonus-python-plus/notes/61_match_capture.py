def greet(words):
    match words:
        case ["hello", name]:
            return f"Hello, {name}!"
        case ["bye", *names]:
            return f"Goodbye to {len(names)} people"
        case other:
            return f"What does {other} mean?"


print(greet(["hello", "Ana"]))
print(greet(["bye", "Ben", "Carla"]))
print(greet(["dance"]))
