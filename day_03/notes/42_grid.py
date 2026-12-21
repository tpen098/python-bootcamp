from guizero import App, Box, PushButton, Text, TextBox

app = App(title="Login", width=300, height=150)

form = Box(app, layout="grid")

Text(form, text="Username", grid=[0, 0])
TextBox(form, grid=[1, 0])

Text(form, text="Password", grid=[0, 1])
TextBox(form, hide_text=True, grid=[1, 1])

PushButton(form, text="Log in", grid=[1, 2])

app.display()
