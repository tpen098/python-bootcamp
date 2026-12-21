from guizero import App, PushButton, TextBox


def check_age():
    try:
        age = int(age_box.value)
        print("Age:", age)
    except ValueError:
        app.error("Invalid age", "Enter a whole number.")


app = App(title="Dialogs", width=300, height=150)
age_box = TextBox(app)
PushButton(app, text="Submit", command=check_age)

app.display()
