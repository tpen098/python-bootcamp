from guizero import App, Box, PushButton, Text

app = App(title="Notes", width=420, height=240)

top = Box(app, width="fill", border=True)
Text(top, text="My Notes", size=16)

side = Box(app, align="left", height="fill", border=True)
PushButton(side, text="New")
PushButton(side, text="Delete")

main = Box(app, width="fill", height="fill", border=True)
Text(main, text="Pick a note")

app.display()
