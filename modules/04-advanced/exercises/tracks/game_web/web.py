from flask import Flask, render_template

from models.party import create_sample_party

app = Flask(__name__)
party = create_sample_party()

# TODO: "/" shows index.html

# TODO: "/characters/<character_id>" shows details.html for that character

# TODO: "/characters" shows list.html with every character

# TODO (forms): a POST route for each form on the details page

# TODO (errors): abort(404) for an unknown character, and show 404.html for every 404


if __name__ == "__main__":
    app.run(debug=True)
