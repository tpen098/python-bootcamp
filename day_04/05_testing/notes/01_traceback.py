def average(scores):
    return sum(scores) / len(scores)


def report(name, scores):
    print(name, average(scores))


report("Ana", [90, 85, 77])
report("Ben", [])
