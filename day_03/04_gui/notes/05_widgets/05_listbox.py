from guizero import App, ListBox, Text

FRUITS = ["Apple", "Banana", "Mango"]


def update():
    status.value = f"Selected: {fruits.value}"


app = App(title="Widgets", width=300, height=260)
fruits = ListBox(app, items=FRUITS, command=update)
status = Text(app, text="Selected: None")

fruits.append("Grapes")

app.display()
