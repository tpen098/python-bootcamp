from guizero import App, Text, TextBox

app = App(title="Greeter", width=300, height=150)

Text(app, text="Your name")
name_box = TextBox(app, width=20)

app.display()
