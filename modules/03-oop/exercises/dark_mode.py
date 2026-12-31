from guizero import App, CheckBox, Text

app = App(title="Dark Mode", width=300, height=160)

title = Text(app, text="Night owl or early bird?", size=14)
# TODO: Add a CheckBox labeled "Dark mode"
# TODO: When it is ticked, make the window bg "black" and both texts "white"
# TODO: When it is unticked, switch back to bg "white" and black text

app.display()
