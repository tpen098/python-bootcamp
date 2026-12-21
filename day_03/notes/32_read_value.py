from guizero import App, PushButton, Text, TextBox


def greet():
    greeting.value = f"Hello, {name_box.value}!"


app = App(title="Greeter", width=300, height=150)

Text(app, text="Your name")
name_box = TextBox(app, width=20)
PushButton(app, text="Greet", command=greet)
greeting = Text(app, text="")

app.display()
