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
        self.items[name] = self.items.get(name, 0) + 1

    def remove(self, name: str):
        self.items[name] -= 1

        if self.items[name] == 0:
            del self.items[name]

    def clear(self):
        self.items.clear()

    def line_total(self, name: str) -> float:
        return PRODUCTS[name] * self.items[name]

    @property
    def total(self) -> float:
        return sum(self.line_total(name) for name in self.items)

    @property
    def count(self) -> int:
        return sum(self.items.values())


app = Flask(__name__)
cart = Cart()


@app.get("/")
def home():
    return render_template("index.html", products=PRODUCTS, cart=cart)


@app.post("/add")
def add():
    name = request.form["name"]

    if name not in PRODUCTS:
        return "Product not found", 404

    cart.add(name)
    return redirect("/")


@app.post("/remove")
def remove():
    name = request.form["name"]

    if name not in cart.items:
        return "Item not in cart", 404

    cart.remove(name)
    return redirect("/")


@app.post("/clear")
def clear():
    cart.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
