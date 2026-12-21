from guizero import App, Text

app = App(title="Mood Board", width=500, height=160)

happy = Text(app, text=":) Happy", size=25, color="white", bg="green", align="left", width="fill", height="fill")
sad = Text(app, text=":( Sad", size=25, color="white", bg="blue", align="right", width="fill", height="fill")

app.display()
