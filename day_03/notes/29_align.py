from guizero import App, Text

app = App(title="Sample App", width=400, height=200)

left = Text(app, text="Left", align="left")
right = Text(app, text="Right", align="right")

app.display()
