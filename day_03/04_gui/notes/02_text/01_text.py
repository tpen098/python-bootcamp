from guizero import App, Text

app = App(title="Sample App", width=400, height=200)

message = Text(app, text="Hello")
next_message = Text(app, text="World")

app.display()
