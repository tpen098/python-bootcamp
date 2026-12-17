from flask import Flask, redirect, render_template, request

PRODUCTS = {
    "Apple": 25.00,
    "Bread": 65.00,
    "Milk": 98.50,
    "Eggs": 120.00,
    "Coffee": 210.00,
}


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, name: str):
        """TODO: Add one of name to items, a dict of name to quantity"""

    def remove(self, name: str):
        """TODO: Take one of name away, and drop it from items when none are left"""

    def clear(self):
        """TODO: Empty the cart"""

    def line_total(self, name: str) -> float:
        """TODO: Return the price of name times its quantity"""

    @property
    def total(self) -> float:
        """TODO: Return the sum of every line total"""

    @property
    def count(self) -> int:
        """TODO: Return how many items are in the cart, counting quantities"""


app = Flask(__name__)
cart = Cart()


@app.get("/")
def home():
    return render_template("index.html", products=PRODUCTS, cart=cart)


# TODO: POST "/add" adds the product named in request.form["name"], then goes back to "/"
# TODO: Return "Product not found" with status 404 for a name not in PRODUCTS

# TODO: POST "/remove" removes one of request.form["name"], then goes back to "/"

# TODO: POST "/clear" empties the cart, then goes back to "/"


if __name__ == "__main__":
    app.run(debug=True)

# Challenge: Add a quantity box beside each Add button
# Challenge: Give 10% off when the total is over PHP 500
