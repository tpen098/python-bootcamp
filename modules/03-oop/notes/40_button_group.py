from guizero import App, ButtonGroup, Text

SIZES = ["Small", "Medium", "Large"]


def update():
    status.value = f"Size: {size.value}"


app = App(title="Widgets", width=300, height=180)
size = ButtonGroup(app, options=SIZES, command=update)
size.value = "Medium"
status = Text(app, text="Size: Medium")

app.display()
