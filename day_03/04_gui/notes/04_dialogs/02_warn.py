from guizero import App, PushButton


def show_warning():
    app.warn("Warning", "The battery is low.")


app = App(title="Dialogs", width=300, height=150)
PushButton(app, text="Check battery", command=show_warning)

app.display()
