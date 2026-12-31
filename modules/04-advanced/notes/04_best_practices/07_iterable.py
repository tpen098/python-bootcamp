from typing import Iterable


def greet(names: Iterable[str]) -> None:
    for name in names:
        print(f"Hi, {name}!")


greet(["Ana", "Ben"])
greet(("Carla", "Dan"))
