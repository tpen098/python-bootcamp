names: list[str] = ["Ana", "Ben"]


def find(names: list[str], wanted: str) -> str | None:
    for name in names:
        if name == wanted:
            return name

    return None


print(find(names, "Ben"))
print(find(names, "Zoe"))
