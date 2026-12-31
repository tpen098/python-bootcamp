from guizero import App, PushButton, Text


def increment():
    count.value = int(count.value) + 1


# TODO: Add decrement(). Never go below 0


app = App(title="Counter", width=200, height=150)

count = Text(app, text="0", size=32)
PushButton(app, text="+", command=increment)
# TODO: Add a "-" button that runs decrement
# TODO: Style the window with bg, color, font, and size

app.display()
