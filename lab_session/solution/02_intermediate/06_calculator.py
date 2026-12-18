from guizero import App, Box, PushButton, Text

KEYS = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]


def compute(first: float, operator: str, second: float) -> float:
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    return first / second


def format_number(number: float) -> str:
    if number.is_integer():
        return str(int(number))
    return str(round(number, 10))


class Calculator:
    def __init__(self):
        self.clear()

    def clear(self):
        self.display = "0"
        self.stored = None
        self.operator = None
        self.start_new = True

    def press_digit(self, digit: str):
        if self.start_new:
            self.display = digit
            self.start_new = False
        elif self.display == "0":
            self.display = digit
        else:
            self.display += digit

    def press_point(self):
        if self.start_new:
            self.display = "0."
            self.start_new = False
        elif "." not in self.display:
            self.display += "."

    def press_operator(self, operator: str):
        if self.operator is not None and not self.start_new:
            self.equals()

        if self.display == "Error":
            return

        self.stored = float(self.display)
        self.operator = operator
        self.start_new = True

    def equals(self):
        if self.operator is None:
            return

        try:
            result = compute(self.stored, self.operator, float(self.display))
            self.display = format_number(result)
        except ZeroDivisionError:
            self.display = "Error"

        self.stored = None
        self.operator = None
        self.start_new = True

    def press(self, key: str):
        if key.isdecimal():
            self.press_digit(key)
        elif key == ".":
            self.press_point()
        elif key == "=":
            self.equals()
        elif key == "C":
            self.clear()
        else:
            self.press_operator(key)


check = Calculator()
for key in "12+3=":
    check.press(key)
print(check.display)  # 15

check.clear()
for key in "2+3*4=":
    check.press(key)
print(check.display)  # 20, keys run left to right like a pocket calculator

check.clear()
for key in "7/0=":
    check.press(key)
print(check.display)  # Error

calculator = Calculator()


def press(key: str):
    calculator.press(key)
    display.value = calculator.display


app = App(title="Calculator", width=260, height=330, bg="#f1f5f9")

display = Text(app, text="0", size=26, font="Arial", width="fill", align="top")
keypad = Box(app, layout="grid")
for row, keys in enumerate(KEYS):
    for column, key in enumerate(keys):
        PushButton(keypad, text=key, grid=[column, row], width=3, command=press, args=[key])

clear_button = PushButton(app, text="C", width=14, command=press, args=["C"])
clear_button.bg = "#dc2626"
clear_button.text_color = "white"

app.display()
