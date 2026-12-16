from guizero import App, ListBox, Text


def update():
    status.value = f"Selected: {fruits.value}"


app = App(title="Widgets", width=300, height=200)
fruits = ListBox(app, items=["Apple", "Banana", "Mango"], command=update)
status = Text(app, text="Selected: None")

fruits.append("Grapes")

app.display()
