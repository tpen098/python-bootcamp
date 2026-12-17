from math import isfinite

from guizero import App, Combo, PushButton, Slider, Text, TextBox

TIPS = ["0%", "10%", "15%", "20%"]


def split_bill(total: float, tip_percent: int, people: int) -> float:
    """Return what each person pays after adding the tip"""
    return total * (1 + tip_percent / 100) / people


print(split_bill(1000, 10, 4))  # 275.0
print(split_bill(999, 0, 3))  # 333.0


def calculate():
    try:
        total = float(bill_box.value)
    except ValueError:
        total = 0

    if not isfinite(total) or total <= 0:
        result.value = "Enter a bill amount above 0"
        result.text_color = "#b91c1c"
        return

    tip_percent = int(tip_combo.value.rstrip("%"))
    people = int(people_slider.value)
    share = split_bill(total, tip_percent, people)

    result.value = f"Each person pays PHP {share:,.2f}"
    result.text_color = "#15803d"


app = App(title="Bill Splitter", width=320, height=300, bg="#f1f5f9")

Text(app, text="Bill amount (PHP)", font="Arial")
bill_box = TextBox(app, width=16)
Text(app, text="Tip", font="Arial")
tip_combo = Combo(app, options=TIPS, selected="10%")
Text(app, text="People", font="Arial")
people_slider = Slider(app, start=1, end=10)

button = PushButton(app, text="Split", command=calculate)
button.bg = "#2563eb"
button.text_color = "white"
result = Text(app, text="", size=13, font="Arial", bold=True)

app.display()
