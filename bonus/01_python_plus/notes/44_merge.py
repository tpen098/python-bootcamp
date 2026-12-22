morning = ["Ana", "Ben"]
evening = ["Carla", "Dan"]
print([*morning, *evening])

defaults = {"theme": "light", "size": 12}
chosen = {"theme": "dark"}
print({**defaults, **chosen})
