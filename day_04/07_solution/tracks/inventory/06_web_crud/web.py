from flask import Flask, redirect, render_template, request

from models.inventory import create_sample_inventory
from models.product import PhysicalProduct

app = Flask(__name__)
inventory = create_sample_inventory()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/products")
def list_products():
    return render_template("list.html", products=inventory.items)


@app.get("/products/new")
def new_product():
    return render_template("new.html")


@app.post("/products/new")
def create_product():
    product_code = request.form["product_code"].strip()
    if product_code == "new":
        return "Product code 'new' is reserved", 400

    name = request.form["name"]
    stock = int(request.form["stock"])

    inventory.add(PhysicalProduct(product_code, name, stock))

    return redirect(f"/products/{product_code}")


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


@app.get("/products/<code>/edit")
def edit_product(code):
    product = inventory.find(code)

    if product is None:
        return "Product not found", 404

    return render_template("edit.html", product=product)


@app.post("/products/<code>/edit")
def update_product(code):
    product = inventory.find(code)

    if product is None:
        return "Product not found", 404

    product.rename(request.form["name"])

    return redirect(f"/products/{code}")


@app.post("/products/<code>/delete")
def delete_product(code):
    inventory.remove(code)

    return redirect("/products")


if __name__ == "__main__":
    app.run(debug=True)
