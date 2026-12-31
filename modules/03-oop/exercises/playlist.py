from guizero import App, ListBox, PushButton, Text, TextBox

SONGS = ["Buwan", "Tadhana", "Mundo"]

app = App(title="Playlist", width=300, height=280)

# TODO: Add a ListBox with SONGS. When a song is picked, show "Now playing: <song>"
# TODO: Add a TextBox and an "Add" button that appends the typed song to the list
now_playing = Text(app, text="Now playing: nothing")

app.display()
