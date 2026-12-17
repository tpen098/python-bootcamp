import pytest

import web
from models.party import create_sample_party


@pytest.fixture
def client():
    web.party = create_sample_party()
    return web.app.test_client()


def test_home_page(client):
    assert client.get("/").status_code == 200


def test_list_shows_samples(client):
    page = client.get("/characters").get_data(as_text=True)

    assert "Aria" in page


def test_missing_record(client):
    assert client.get("/characters/X999").status_code == 404


def test_create(client):
    data = {"character_id": "C004", "name": "Test", "health": "5"}

    response = client.post("/characters/new", data=data)

    assert response.status_code == 302
    assert web.party.find("C004") is not None


def test_reserved_id_cannot_be_created(client):
    data = {"character_id": "new", "name": "Test", "health": "5"}

    response = client.post("/characters/new", data=data)

    assert response.status_code == 400
    assert web.party.find("new") is None


def test_skill_keeps_the_selected_target(client):
    response = client.post("/characters/C001/skill", data={"target": "C003"}, follow_redirects=True)
    page = response.get_data(as_text=True)

    assert '<option value="C003" selected>' in page
    assert '<option value="C001"' not in page
    assert web.party.find("C003").health == 95


def test_self_target_does_not_spend_energy_or_health(client):
    response = client.post("/characters/C001/skill", data={"target": "C001"})

    assert response.status_code == 400
    assert web.party.find("C001").health == 100
    assert web.party.find("C001").energy == 50


def test_duplicate_id_keeps_collection(client):
    data = {"character_id": "C001", "name": "Copy", "health": "5"}

    response = client.post("/characters/new", data=data)

    assert response.status_code == 400
    assert len(web.party.items) == 3


def test_empty_id_is_refused(client):
    data = {"character_id": "", "name": "Test", "health": "5"}

    assert client.post("/characters/new", data=data).status_code == 400


def test_action_changes_state(client):
    response = client.post("/characters/C001/damage", data={"amount": "1"})

    assert response.status_code == 302
    assert web.party.find("C001").health == 99


def test_invalid_number_shows_error(client):
    response = client.post("/characters/C001/damage", data={"amount": "abc"})

    assert response.status_code == 400
    assert "must be a whole number" in response.get_data(as_text=True)


def test_failed_action_keeps_state(client):
    before = web.party.find("C001").health

    response = client.post("/characters/C001/heal", data={"amount": "0"})

    assert response.status_code == 400
    assert web.party.find("C001").health == before


def test_edit_keeps_id_and_state(client):
    before = web.party.find("C001").health

    client.post("/characters/C001/edit", data={"name": "Renamed"})

    character = web.party.find("C001")
    assert character.name == "Renamed"
    assert character.health == before


def test_empty_name_is_refused(client):
    response = client.post("/characters/C001/edit", data={"name": "  "})

    assert response.status_code == 400
    assert web.party.find("C001").name == "Aria"


def test_get_cannot_delete(client):
    assert client.get("/characters/C003/delete").status_code == 405
    assert web.party.find("C003") is not None


def test_delete(client):
    response = client.post("/characters/C003/delete")

    assert response.status_code == 302
    assert web.party.find("C003") is None


def test_html_is_escaped(client):
    data = {"character_id": "C004", "name": "<b>Bold</b>", "health": "5"}
    client.post("/characters/new", data=data)

    page = client.get("/characters/C004").get_data(as_text=True)

    assert "&lt;b&gt;Bold&lt;/b&gt;" in page


def test_stylesheet_loads(client):
    assert client.get("/static/app.css").status_code == 200
