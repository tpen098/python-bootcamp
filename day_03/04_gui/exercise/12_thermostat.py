from guizero import App, Slider, Text

BOILING_POINT = 100

app = App(title="Thermostat", width=320, height=160)

Text(app, text="Thermostat (Celsius)")
# TODO: Add a Slider from -50 to 150
# TODO: Show "Boiling point!" when the value reaches BOILING_POINT, and nothing otherwise
# TODO: Style the window with bg, color, font, and size
warning = Text(app, text="", color="red")

app.display()
