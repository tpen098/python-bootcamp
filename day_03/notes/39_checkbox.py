from guizero import App, CheckBox, Text


def update():
    if subscribe.value == 1:
        status.value = "Subscribed"
    else:
        status.value = "Not subscribed"


app = App(title="Widgets", width=300, height=150)
subscribe = CheckBox(app, text="Subscribe", command=update)
status = Text(app, text="Not subscribed")

app.display()
