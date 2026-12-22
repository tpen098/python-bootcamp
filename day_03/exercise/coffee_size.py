from guizero import App, ButtonGroup, Text

PRICES = {"Small": 90, "Medium": 120, "Large": 150}

app = App(title="Coffee Order", width=300, height=200)

Text(app, text="Pick a size")
# TODO: Add a ButtonGroup with the sizes in PRICES
# TODO: When the choice changes, show "Total: PHP 120" with the size's price
total = Text(app, text="")

app.display()
