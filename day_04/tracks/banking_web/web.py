from flask import Flask, render_template

from models.bank import create_sample_bank

app = Flask(__name__)
bank = create_sample_bank()

# TODO: "/" shows index.html

# TODO: "/accounts/<account_number>" shows details.html for that account

# TODO: "/accounts" shows list.html with every account

# TODO (forms): a POST route for each form on the details page

# TODO (errors): abort(404) for an unknown account, and show 404.html for every 404


if __name__ == "__main__":
    app.run(debug=True)
