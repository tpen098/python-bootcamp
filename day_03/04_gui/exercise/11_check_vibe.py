from guizero import App, Combo, Text

vibes = {
    "Sleepy": "Get that rest",
    "Productive": "Keep it up",
    "Hungry": "Eat up",
    "Stressed": "Take a break",
}

app = App(title="Check Vibe", width=300, height=160)

Text(app, text="What's your current mood?")
# TODO: Add a Combo with the moods. When it changes, show the matching message
# TODO: Style the window with bg, color, font, and size
message = Text(app, text="")

app.display()
