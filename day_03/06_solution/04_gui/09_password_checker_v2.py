from guizero import App, Box, PushButton, Text, TextBox

CORRECT_PASSWORD = "pass"


def check_password():
    if password_box.value == CORRECT_PASSWORD:
        result.value = "Access granted"
        result.text_color = "#15803d"
    else:
        result.value = "Try again"
        result.text_color = "#b91c1c"
        app.error("Wrong password", "That password is incorrect.")


app = App(title="Password Checker", width=300, height=160, bg="#f1f5f9")

Text(app, text="Enter your password", size=13, font="Arial", bold=True)
password_box = TextBox(app, hide_text=True, width=24)
Box(app, width="fill", height=6)
button = PushButton(app, text="Submit", command=check_password)
button.bg = "#2563eb"
button.text_color = "white"
result = Text(app, text="", font="Arial")

app.display()
