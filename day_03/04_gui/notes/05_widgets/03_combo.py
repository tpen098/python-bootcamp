from guizero import App, Combo, Text

CITIES = ["Manila", "Cebu", "Davao"]


def update():
    status.value = f"Shipping to {city.value}"


app = App(title="Widgets", width=300, height=150)
city = Combo(app, options=CITIES, command=update)
status = Text(app, text="Shipping to Manila")

app.display()
