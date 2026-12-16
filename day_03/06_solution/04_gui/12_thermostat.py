from guizero import App, Slider, Text

BOILING_POINT = 100


def check_temperature(value):
    if int(value) >= BOILING_POINT:
        warning.value = "Boiling point!"
    else:
        warning.value = ""


app = App(title="Thermostat", width=320, height=160)

Text(app, text="Thermostat (Celsius)")
Slider(app, start=-50, end=150, command=check_temperature, width=260)
warning = Text(app, text="", color="red")

app.display()
