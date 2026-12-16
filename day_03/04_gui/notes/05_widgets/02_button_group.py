from guizero import App, ButtonGroup, Text


def update():
    status.value = f"Size: {size.value}"


app = App(title="Widgets", width=300, height=180)
size = ButtonGroup(app, options=["Small", "Medium", "Large"], selected="Medium", command=update)
status = Text(app, text="Size: Medium")

app.display()
