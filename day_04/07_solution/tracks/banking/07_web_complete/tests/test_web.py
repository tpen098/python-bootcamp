import pytest

import web
from models.bank import create_sample_bank


@pytest.fixture
def client():
    web.bank = create_sample_bank()
    return web.app.test_client()


def test_home_page(client):
    assert client.get("/").status_code == 200


def test_list_shows_samples(client):
    page = client.get("/accounts").get_data(as_text=True)

    assert "Ana Reyes" in page


def test_missing_record(client):
    assert client.get("/accounts/X999").status_code == 404


def test_create(client):
    data = {"account_number": "A004", "owner": "Test", "balance": "5"}

    response = client.post("/accounts/new", data=data)

    assert response.status_code == 302
    assert web.bank.find("A004") is not None


def test_reserved_id_cannot_be_created(client):
    data = {"account_number": "new", "owner": "Test", "balance": "5"}

    response = client.post("/accounts/new", data=data)

    assert response.status_code == 400
    assert web.bank.find("new") is None


def test_duplicate_id_keeps_collection(client):
    data = {"account_number": "A001", "owner": "Copy", "balance": "5"}

    response = client.post("/accounts/new", data=data)

    assert response.status_code == 400
    assert len(web.bank.items) == 3


def test_empty_id_is_refused(client):
    data = {"account_number": "", "owner": "Test", "balance": "5"}

    assert client.post("/accounts/new", data=data).status_code == 400


def test_action_changes_state(client):
    response = client.post("/accounts/A001/withdraw", data={"amount": "1"})

    assert response.status_code == 302
    assert web.bank.find("A001").balance == 4999


def test_invalid_number_shows_error(client):
    response = client.post("/accounts/A001/withdraw", data={"amount": "abc"})

    assert response.status_code == 400
    assert "must be a whole number" in response.get_data(as_text=True)


def test_failed_action_keeps_state(client):
    before = web.bank.find("A001").balance

    response = client.post("/accounts/A001/deposit", data={"amount": "0"})

    assert response.status_code == 400
    assert web.bank.find("A001").balance == before


def test_edit_keeps_id_and_state(client):
    before = web.bank.find("A001").balance

    client.post("/accounts/A001/edit", data={"owner": "Renamed"})

    account = web.bank.find("A001")
    assert account.owner == "Renamed"
    assert account.balance == before


def test_empty_name_is_refused(client):
    response = client.post("/accounts/A001/edit", data={"owner": "  "})

    assert response.status_code == 400
    assert web.bank.find("A001").owner == "Ana Reyes"


def test_get_cannot_delete(client):
    assert client.get("/accounts/A003/delete").status_code == 405
    assert web.bank.find("A003") is not None


def test_delete(client):
    response = client.post("/accounts/A003/delete")

    assert response.status_code == 302
    assert web.bank.find("A003") is None


def test_refused_delete_keeps_record(client):
    response = client.post("/accounts/A001/delete")

    assert response.status_code == 400
    assert web.bank.find("A001") is not None


def test_html_is_escaped(client):
    data = {"account_number": "A004", "owner": "<b>Bold</b>", "balance": "5"}
    client.post("/accounts/new", data=data)

    page = client.get("/accounts/A004").get_data(as_text=True)

    assert "&lt;b&gt;Bold&lt;/b&gt;" in page


def test_stylesheet_loads(client):
    assert client.get("/static/app.css").status_code == 200
