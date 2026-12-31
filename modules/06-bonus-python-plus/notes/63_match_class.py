class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


def locate(point):
    match point:
        case Point(x=0, y=0):
            return "Origin"
        case Point(x=0, y=y):
            return f"On the y-axis at {y}"
        case Point(x=x, y=0):
            return f"On the x-axis at {x}"
        case Point():
            return "Somewhere else"


print(locate(Point(0, 0)))
print(locate(Point(0, 4)))
print(locate(Point(3, 5)))
