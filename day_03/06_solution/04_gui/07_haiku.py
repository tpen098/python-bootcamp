from guizero import App, Text

message = """Loops within loops again
A silent function returns
The logic is clear"""

app = App(title="Haiku", width=360, height=160)

Text(app, text=message, size=14)

app.display()
