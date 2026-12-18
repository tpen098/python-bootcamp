from guizero import App, Box, PushButton, Text, TextBox

CORRECT_PASSWORD = "pass"


def check_password():
    # TODO: Compare password_box.value with CORRECT_PASSWORD
    # TODO: Show "Access granted" in green or "Try again" in red in the result Text
    pass


app = App(title="Password Checker", width=300, height=160)

Text(app, text="Enter your password")
password_box = TextBox(app, hide_text=True)
# TODO: Add a Submit button that runs check_password
# TODO: Style the window with bg, color, font, and size
result = Text(app, text="")

app.display()
