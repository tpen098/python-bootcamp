import math
import random

MAX_ROLLS = 3


def roll_dice(sides):
    if sides == 6:
        return random.randint(1, sides)

    return math.ceil(random.random() * sides)


for _ in range(MAX_ROLLS):
    print(roll_dice(6))
