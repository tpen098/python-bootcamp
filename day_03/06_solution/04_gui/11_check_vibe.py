from guizero import App, Combo, Text

vibes = {
    "Sleepy": "Get that rest",
    "Productive": "Keep it up",
    "Hungry": "Eat up",
    "Stressed": "Take a break",
}


def show_vibe():
    message.value = vibes[mood.value]


app = App(title="Check Vibe", width=300, height=160)

Text(app, text="What's your current mood?")
mood = Combo(app, options=list(vibes.keys()), command=show_vibe)
message = Text(app, text=vibes["Sleepy"])

app.display()
