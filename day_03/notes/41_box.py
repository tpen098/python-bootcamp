from guizero import App, Box, PushButton, Text, TextBox

app = App(title="Layout", width=400, height=150)

left = Box(app, align="left", width="fill", border=True)
Text(left, text="I'm on the left")

right = Box(app, align="right", width="fill", border=True)
TextBox(right)
PushButton(right, text="Click me")

app.display()
