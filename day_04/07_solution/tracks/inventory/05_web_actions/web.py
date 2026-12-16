from flask import Flask, redirect, render_template, request

from models.inventory import create_sample_inventory

app = Flask(__name__)
inventory = create_sample_inventory()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/products")
def list_products():
    return render_template("list.html", products=inventory.items)


@app.get("/products/<code>")
def show_product(code):
    product = inventory.find(code)

    if product is None:
        return "Product not found", 404

    return render_template("details.html", product=product)


@app.post("/products/<code>/restock")
def restock(code):
    product = inventory.find(code)

    if product is None:
        return "Product not found", 404

    quantity = int(request.form["quantity"])
    product.restock(quantity)

    return redirect(f"/products/{code}")


@app.post("/products/<code>/sell")
def sell(code):
    product = inventory.find(code)

    if product is None:
        return "Product not found", 404

    quantity = int(request.form["quantity"])
    product.sell(quantity)

    return redirect(f"/products/{code}")


if __name__ == "__main__":
    app.run(debug=True)
