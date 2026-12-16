from guizero import App, Slider, Text


def update(value):
    status.value = f"Volume: {value}"


app = App(title="Widgets", width=300, height=150)
Slider(app, start=0, end=100, command=update)
status = Text(app, text="Volume: 0")

app.display()
