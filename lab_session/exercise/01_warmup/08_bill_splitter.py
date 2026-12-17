from guizero import App, Combo, PushButton, Slider, Text, TextBox

TIPS = ["0%", "10%", "15%", "20%"]


def split_bill(total: float, tip_percent: int, people: int) -> float:
    """Return what each person pays after adding the tip"""
    pass


print(split_bill(1000, 10, 4))  # 275.0
print(split_bill(999, 0, 3))  # 333.0


def calculate():
    # TODO: Read the bill from bill_box; show "Enter a bill amount above 0" in red for a bad or zero amount
    # TODO: Turn tip_combo.value such as "15%" into 15, and read the number of people from people_slider
    # TODO: Show "Each person pays PHP 275.00" in green
    pass


app = App(title="Bill Splitter", width=320, height=300, bg="#f1f5f9")

Text(app, text="Bill amount (PHP)", font="Arial")
bill_box = TextBox(app, width=16)
Text(app, text="Tip", font="Arial")
tip_combo = Combo(app, options=TIPS, selected="10%")
Text(app, text="People", font="Arial")
people_slider = Slider(app, start=1, end=10)

# TODO: Add a Split button that runs calculate
result = Text(app, text="", size=13, font="Arial", bold=True)

app.display()

# Challenge: Add a box for a fixed service charge on top of the tip
