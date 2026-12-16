from guizero import App, Text

app = App(title="Mood Board", width=500, height=160)

# TODO: Style this Text: size 25, white text on a green background, aligned left
happy = Text(app, text=":) Happy")

# TODO: Style this Text: size 25, white text on a blue background, aligned right
sad = Text(app, text=":( Sad")

app.display()
