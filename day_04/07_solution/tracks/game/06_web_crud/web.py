from flask import Flask, redirect, render_template, request, url_for

from models.party import create_sample_party
from models.character import Knight

app = Flask(__name__)
party = create_sample_party()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/characters")
def list_characters():
    return render_template("list.html", characters=party.items)


@app.get("/characters/new")
def new_character():
    return render_template("new.html")


@app.post("/characters/new")
def create_character():
    character_id = request.form["character_id"].strip()
    if character_id == "new":
        return "Character ID 'new' is reserved", 400

    name = request.form["name"]
    health = int(request.form["health"])

    party.add(Knight(character_id, name, health))

    return redirect(f"/characters/{character_id}")


@app.get("/characters/<character_id>")
def show_character(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    return render_template("details.html", character=character, characters=party.items)


@app.post("/characters/<character_id>/heal")
def heal(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    amount = int(request.form["amount"])
    character.heal(amount)

    return redirect(f"/characters/{character_id}")


@app.post("/characters/<character_id>/damage")
def take_damage(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    amount = int(request.form["amount"])
    character.take_damage(amount)

    return redirect(f"/characters/{character_id}")


@app.post("/characters/<character_id>/rest")
def rest(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    character.rest()
    return redirect(f"/characters/{character_id}")


@app.post("/characters/<character_id>/skill")
def use_skill(character_id):
    character = party.find(character_id)
    target = party.find(request.form.get("target", ""))

    if character is None or target is None:
        return "Character not found", 404

    if target is character:
        return "Choose a different character as the target", 400

    character.use_skill(target)

    return redirect(url_for("show_character", character_id=character_id, target=target.character_id))


@app.get("/characters/<character_id>/edit")
def edit_character(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    return render_template("edit.html", character=character)


@app.post("/characters/<character_id>/edit")
def update_character(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    character.rename(request.form["name"])

    return redirect(f"/characters/{character_id}")


@app.post("/characters/<character_id>/delete")
def delete_character(character_id):
    party.remove(character_id)

    return redirect("/characters")


if __name__ == "__main__":
    app.run(debug=True)
