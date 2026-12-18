from flask import Flask, redirect, render_template, request

from models.inventory import create_sample_inventory
from models.product import PhysicalProduct

app = Flask(__name__)
inventory = create_sample_inventory()


def read_number(field):
    text = request.form.get(field, "").strip()

    if not text.isdecimal():
        label = field.replace("_", " ").capitalize()
        raise ValueError(f"{label} must be a whole number")

    return int(text)


def render_details(product, error):
    page = render_template("details.html", product=product, error=str(error))
    return page, 400


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/products")
def list_products():
    return render_template("list.html", products=inventory.items)


@app.get("/products/new")
def new_product():
    return render_template("new.html", form={})


@app.post("/products/new")
def create_product():
    product_code = request.form.get("product_code", "").strip()

    try:
        if product_code == "new":
            raise ValueError("Product code 'new' is reserved")

        name = request.form.get("name", "")
        stock = read_number("stock")
        inventory.add(PhysicalProduct(product_code, name, stock))
    except ValueError as error:
        return render_template("new.html", form=request.form, error=str(error)), 400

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

    try:
        quantity = read_number("quantity")
        product.restock(quantity)
    except ValueError as error:
        return render_details(product, error)

    return redirect(f"/products/{code}")


@app.post("/products/<code>/sell")
def sell(code):
    product = inventory.find(code)

    if product is None:
        return "Product not found", 404

    try:
        quantity = read_number("quantity")
        product.sell(quantity)
    except ValueError as error:
        return render_details(product, error)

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

    try:
        product.rename(request.form.get("name", ""))
    except ValueError as error:
        return render_template("edit.html", product=product, error=str(error)), 400

    return redirect(f"/products/{code}")


@app.post("/products/<code>/delete")
def delete_product(code):
    product = inventory.find(code)

    if product is None:
        return "Product not found", 404

    try:
        inventory.remove(code)
    except ValueError as error:
        return render_details(product, error)

    return redirect("/products")


if __name__ == "__main__":
    app.run(debug=True)
