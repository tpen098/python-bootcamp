from flask import Flask, render_template

from models.party import create_sample_party

app = Flask(__name__)
party = create_sample_party()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/characters")
def list_characters():
    return render_template("list.html", characters=party.items)


@app.get("/characters/<character_id>")
def show_character(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    return render_template("details.html", character=character, characters=party.items)


if __name__ == "__main__":
    app.run(debug=True)
