from guizero import App, Text

app = App(title="Fill", width=360, height=220, bg="white")

Text(app, text="Header", bg="lightblue", width="fill")
Text(app, text="Footer", bg="gold", align="bottom")
Text(app, text="Content", width="fill", height="fill")

app.display()
