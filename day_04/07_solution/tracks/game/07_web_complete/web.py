from flask import Flask, redirect, render_template, request, url_for

from models.party import create_sample_party
from models.character import Knight

app = Flask(__name__)
party = create_sample_party()


def read_number(field):
    text = request.form.get(field, "").strip()

    if not text.isdigit():
        label = field.replace("_", " ").capitalize()
        raise ValueError(f"{label} must be a whole number")

    return int(text)


def render_details(character, error):
    page = render_template(
        "details.html", character=character, characters=party.items, error=str(error)
    )
    return page, 400


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/characters")
def list_characters():
    return render_template("list.html", characters=party.items)


@app.get("/characters/new")
def new_character():
    return render_template("new.html", form={})


@app.post("/characters/new")
def create_character():
    character_id = request.form.get("character_id", "").strip()

    try:
        if character_id == "new":
            raise ValueError("Character ID 'new' is reserved")

        name = request.form.get("name", "")
        health = read_number("health")
        party.add(Knight(character_id, name, health))
    except ValueError as error:
        return render_template("new.html", form=request.form, error=str(error)), 400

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

    try:
        amount = read_number("amount")
        character.heal(amount)
    except ValueError as error:
        return render_details(character, error)

    return redirect(f"/characters/{character_id}")


@app.post("/characters/<character_id>/damage")
def take_damage(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    try:
        amount = read_number("amount")
        character.take_damage(amount)
    except ValueError as error:
        return render_details(character, error)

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
        return render_details(character, "Choose a different character as the target")

    try:
        character.use_skill(target)
    except ValueError as error:
        return render_details(character, error)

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

    try:
        character.rename(request.form.get("name", ""))
    except ValueError as error:
        return render_template("edit.html", character=character, error=str(error)), 400

    return redirect(f"/characters/{character_id}")


@app.post("/characters/<character_id>/delete")
def delete_character(character_id):
    character = party.find(character_id)

    if character is None:
        return "Character not found", 404

    try:
        party.remove(character_id)
    except ValueError as error:
        return render_details(character, error)

    return redirect("/characters")


if __name__ == "__main__":
    app.run(debug=True)
