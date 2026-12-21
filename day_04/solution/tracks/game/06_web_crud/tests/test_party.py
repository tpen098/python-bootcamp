import pytest

from models.character import Knight
from models.party import create_sample_party


def test_find_returns_none_when_missing():
    party = create_sample_party()

    assert party.find("C999") is None


def test_duplicate_id_is_refused():
    party = create_sample_party()

    with pytest.raises(ValueError):
        party.add(Knight("C001", "Copy"))

    assert len(party.items) == 3


def test_remove_character():
    party = create_sample_party()

    party.remove("C003")

    assert party.find("C003") is None


def test_remove_missing_character_is_refused():
    party = create_sample_party()

    with pytest.raises(ValueError):
        party.remove("C999")

    assert len(party.items) == 3
