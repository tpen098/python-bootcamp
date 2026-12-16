from guizero import App, Text

app = App(title="Sample App", width=400, height=200)

message = Text(
    app,
    text="Hello",
    size=24,
    font="Arial",
    color="white",
    bg="navy",
)

app.display()
