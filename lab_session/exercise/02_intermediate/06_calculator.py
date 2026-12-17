from guizero import App, Box, PushButton, Text

KEYS = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]


def compute(first: float, operator: str, second: float) -> float:
    """TODO: Return first + - * or / second, depending on operator"""


def format_number(number: float) -> str:
    """TODO: Return "15" for 15.0 and "0.5" for 0.5"""


class Calculator:
    def __init__(self):
        self.clear()

    def clear(self):
        self.display = "0"
        self.stored = None
        self.operator = None
        self.start_new = True

    def press_digit(self, digit: str):
        """TODO: Start a new number when start_new is True, otherwise add digit to the end

        Replace a lone "0" instead of making "07"
        """

    def press_point(self):
        """TODO: Add "." once per number; start a new number as "0." """

    def press_operator(self, operator: str):
        """TODO: Store the number on display and the operator, and get ready for a new number

        If an operator is already waiting, run equals() first so 2 + 3 + shows 5
        """

    def equals(self):
        """TODO: Show the result of stored, operator, and the number on display

        Show "Error" when dividing by zero, then forget the stored number and operator
        """

    def press(self, key: str):
        """TODO: Send key to the matching method: digits, ".", "=", "C", or an operator"""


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
    # TODO: Pass key to calculator, then show calculator.display in display
    pass


app = App(title="Calculator", width=260, height=330, bg="#f1f5f9")

display = Text(app, text="0", size=26, font="Arial", width="fill", align="top")
keypad = Box(app, layout="grid")
# TODO: Add one PushButton per key in KEYS inside keypad, using grid=[column, row]
# TODO: Each button runs press with its own key (command=press, args=[key])

# TODO: Add a red C button under the keypad that runs press with "C"

app.display()
