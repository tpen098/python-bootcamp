def add_leave(days: int, current: int) -> int:
    return current + days


names: list[str] = ["Ana", "Ben"]
rates: dict[str, float] = {"PHP": 58.4}


def find_name(names: list[str], wanted: str) -> str | None:
    for name in names:
        if name == wanted:
            return name

    return None


print(add_leave(2, 15))
print(find_name(names, "Ben"))
print(add_leave("2", "15"))
