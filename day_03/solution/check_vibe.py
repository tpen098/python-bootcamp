from guizero import App, Combo, Text

vibes = {
    "Sleepy": "Get that rest",
    "Productive": "Keep it up",
    "Hungry": "Eat up",
    "Stressed": "Take a break",
}


def show_vibe():
    message.value = vibes[mood.value]


app = App(title="Check Vibe", width=300, height=160, bg="#fef3c7")

Text(app, text="What's your current mood?", font="Arial", size=13, bold=True)
mood = Combo(app, options=list(vibes.keys()), command=show_vibe)
mood.bg = "white"
message = Text(app, text=vibes["Sleepy"], size=18, color="#b45309", height="fill")

app.display()
