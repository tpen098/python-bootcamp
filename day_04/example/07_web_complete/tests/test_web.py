import pytest

import web
from models.company import create_sample_company


@pytest.fixture
def client():
    web.company = create_sample_company()
    return web.app.test_client()


def test_home_page(client):
    assert client.get("/").status_code == 200


def test_list_shows_samples(client):
    page = client.get("/employees").get_data(as_text=True)

    assert "Ana Cruz" in page


def test_missing_record(client):
    assert client.get("/employees/X999").status_code == 404


def test_create(client):
    data = {"employee_id": "E004", "name": "Test", "leave_days": "5"}

    response = client.post("/employees/new", data=data)

    assert response.status_code == 302
    assert web.company.find("E004") is not None


def test_reserved_id_cannot_be_created(client):
    data = {"employee_id": "new", "name": "Test", "leave_days": "5"}

    response = client.post("/employees/new", data=data)

    assert response.status_code == 400
    assert web.company.find("new") is None


def test_duplicate_id_keeps_collection(client):
    data = {"employee_id": "E001", "name": "Copy", "leave_days": "5"}

    response = client.post("/employees/new", data=data)

    assert response.status_code == 400
    assert len(web.company.items) == 3


def test_empty_id_is_refused(client):
    data = {"employee_id": "", "name": "Test", "leave_days": "5"}

    assert client.post("/employees/new", data=data).status_code == 400


def test_action_changes_state(client):
    response = client.post("/employees/E001/take-leave", data={"days": "1"})

    assert response.status_code == 302
    assert web.company.find("E001").leave_days == 14


def test_invalid_number_shows_error(client):
    response = client.post("/employees/E001/take-leave", data={"days": "abc"})

    assert response.status_code == 400
    assert "must be a whole number" in response.get_data(as_text=True)


def test_failed_action_keeps_state(client):
    before = web.company.find("E001").leave_days

    response = client.post("/employees/E001/add-leave", data={"days": "0"})

    assert response.status_code == 400
    assert web.company.find("E001").leave_days == before


def test_edit_keeps_id_and_state(client):
    before = web.company.find("E001").leave_days

    client.post("/employees/E001/edit", data={"name": "Renamed"})

    employee = web.company.find("E001")
    assert employee.name == "Renamed"
    assert employee.leave_days == before


def test_empty_name_is_refused(client):
    response = client.post("/employees/E001/edit", data={"name": "  "})

    assert response.status_code == 400
    assert web.company.find("E001").name == "Ana Cruz"


def test_get_cannot_delete(client):
    assert client.get("/employees/E003/delete").status_code == 405
    assert web.company.find("E003") is not None


def test_delete(client):
    response = client.post("/employees/E003/delete")

    assert response.status_code == 302
    assert web.company.find("E003") is None


def test_refused_delete_keeps_record(client):
    response = client.post("/employees/E001/delete")

    assert response.status_code == 400
    assert web.company.find("E001") is not None


def test_html_is_escaped(client):
    data = {"employee_id": "E004", "name": "<b>Bold</b>", "leave_days": "5"}
    client.post("/employees/new", data=data)

    page = client.get("/employees/E004").get_data(as_text=True)

    assert "&lt;b&gt;Bold&lt;/b&gt;" in page


def test_stylesheet_loads(client):
    assert client.get("/static/app.css").status_code == 200
