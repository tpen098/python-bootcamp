from flask import Flask, render_template

from models.inventory import create_sample_inventory

app = Flask(__name__)
inventory = create_sample_inventory()

# TODO: "/" shows index.html

# TODO: "/products/<product_code>" shows details.html for that product

# TODO: "/products" shows list.html with every product

# TODO (forms): a POST route for each form on the details page

# TODO (errors): abort(404) for an unknown product, and show 404.html for every 404


if __name__ == "__main__":
    app.run(debug=True)
