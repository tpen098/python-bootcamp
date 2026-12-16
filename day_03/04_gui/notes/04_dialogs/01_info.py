from guizero import App, PushButton


def show_info():
    app.info("Information", "Your file was saved.")


app = App(title="Dialogs", width=300, height=150)
PushButton(app, text="Save", command=show_info)

app.display()
