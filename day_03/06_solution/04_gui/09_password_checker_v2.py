from guizero import App, PushButton, Text, TextBox

CORRECT_PASSWORD = "pass"


def check_password():
    if password_box.value == CORRECT_PASSWORD:
        result.value = "Access granted"
        result.text_color = "green"
    else:
        result.value = "Try again"
        result.text_color = "red"
        app.error("Wrong password", "That password is incorrect.")


app = App(title="Password Checker", width=300, height=160)

Text(app, text="Enter your password")
password_box = TextBox(app, hide_text=True)
PushButton(app, text="Submit", command=check_password)
result = Text(app, text="")

app.display()
