import pytest

import web
from models.inventory import create_sample_inventory


@pytest.fixture
def client():
    web.inventory = create_sample_inventory()
    return web.app.test_client()


def test_home_page(client):
    assert client.get("/").status_code == 200


def test_list_shows_samples(client):
    page = client.get("/products").get_data(as_text=True)

    assert "Keyboard" in page


def test_missing_record(client):
    assert client.get("/products/X999").status_code == 404


def test_create(client):
    data = {"product_code": "P004", "name": "Test", "stock": "5"}

    response = client.post("/products/new", data=data)

    assert response.status_code == 302
    assert web.inventory.find("P004") is not None


def test_reserved_id_cannot_be_created(client):
    data = {"product_code": "new", "name": "Test", "stock": "5"}

    response = client.post("/products/new", data=data)

    assert response.status_code == 400
    assert web.inventory.find("new") is None


def test_duplicate_id_keeps_collection(client):
    data = {"product_code": "P001", "name": "Copy", "stock": "5"}

    response = client.post("/products/new", data=data)

    assert response.status_code == 400
    assert len(web.inventory.items) == 3


def test_empty_id_is_refused(client):
    data = {"product_code": "", "name": "Test", "stock": "5"}

    assert client.post("/products/new", data=data).status_code == 400


def test_action_changes_state(client):
    response = client.post("/products/P001/sell", data={"quantity": "1"})

    assert response.status_code == 302
    assert web.inventory.find("P001").stock == 9


def test_invalid_number_shows_error(client):
    response = client.post("/products/P001/sell", data={"quantity": "abc"})

    assert response.status_code == 400
    assert "must be a whole number" in response.get_data(as_text=True)


def test_failed_action_keeps_state(client):
    before = web.inventory.find("P001").stock

    response = client.post("/products/P001/restock", data={"quantity": "0"})

    assert response.status_code == 400
    assert web.inventory.find("P001").stock == before


def test_edit_keeps_id_and_state(client):
    before = web.inventory.find("P001").stock

    client.post("/products/P001/edit", data={"name": "Renamed"})

    product = web.inventory.find("P001")
    assert product.name == "Renamed"
    assert product.stock == before


def test_empty_name_is_refused(client):
    response = client.post("/products/P001/edit", data={"name": "  "})

    assert response.status_code == 400
    assert web.inventory.find("P001").name == "Keyboard"


def test_get_cannot_delete(client):
    assert client.get("/products/P003/delete").status_code == 405
    assert web.inventory.find("P003") is not None


def test_delete(client):
    response = client.post("/products/P003/delete")

    assert response.status_code == 302
    assert web.inventory.find("P003") is None


def test_refused_delete_keeps_record(client):
    response = client.post("/products/P001/delete")

    assert response.status_code == 400
    assert web.inventory.find("P001") is not None


def test_html_is_escaped(client):
    data = {"product_code": "P004", "name": "<b>Bold</b>", "stock": "5"}
    client.post("/products/new", data=data)

    page = client.get("/products/P004").get_data(as_text=True)

    assert "&lt;b&gt;Bold&lt;/b&gt;" in page


def test_stylesheet_loads(client):
    assert client.get("/static/app.css").status_code == 200
