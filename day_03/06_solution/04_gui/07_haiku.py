from guizero import App, Text

message = """Loops within loops again
A silent function returns
The logic is clear"""

app = App(title="Haiku", width=360, height=160, bg="#1e293b")

Text(app, text=message, size=14, font="Times New Roman", color="#f8fafc", italic=True, height="fill")

app.display()
