from guizero import App, PushButton, Text


def increment():
    count.value = int(count.value) + 1


app = App(title="Counter", width=200, height=150)

count = Text(app, text="0", size=32)
PushButton(app, text="+", command=increment)

app.display()
