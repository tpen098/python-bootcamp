from guizero import App, PushButton, Text


def increment():
    count.value = int(count.value) + 1


def decrement():
    if int(count.value) > 0:
        count.value = int(count.value) - 1


app = App(title="Counter", width=200, height=150, bg="#0f172a")

count = Text(app, text="0", size=32, font="Courier New", color="white")
plus = PushButton(app, text="+", command=increment, align="left", width=4)
minus = PushButton(app, text="-", command=decrement, align="right", width=4)
plus.bg = "#16a34a"
minus.bg = "#dc2626"
plus.text_color = minus.text_color = "white"

app.display()
