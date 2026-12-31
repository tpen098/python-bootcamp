from guizero import App, Box, PushButton

app = App(title="Keypad", width=220, height=200)

keys = Box(app, layout="grid")

for number in range(1, 10):
    x = (number - 1) % 3
    y = (number - 1) // 3
    PushButton(keys, text=str(number), grid=[x, y], width=3)

PushButton(keys, text="0", grid=[0, 3, 3, 1], width=13)

app.display()
