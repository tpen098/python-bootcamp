from guizero import App, Box, PushButton, Text, TextBox

app = App(title="Layout", width=400, height=150)

left_box = Box(app, align="left", width="fill", border=True)
Text(left_box, text="I'm on the left")

right_box = Box(app, align="right", width="fill", border=True)
TextBox(right_box)
PushButton(right_box, text="Click me")

app.display()
