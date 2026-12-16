from guizero import App, PushButton, Text


def delete_file():
    if app.yesno("Delete", "Delete this file?"):
        status.value = "Deleted"
    else:
        status.value = "Kept"


app = App(title="Dialogs", width=300, height=150)
PushButton(app, text="Delete file", command=delete_file)
status = Text(app, text="")

app.display()
