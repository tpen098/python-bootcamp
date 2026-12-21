import pytest

from models.character import Knight, Mage
from models.exceptions import InsufficientEnergyError


def test_heal():
    knight = Knight("C001", "Aria")
    knight.take_damage(30)

    knight.heal(10)

    assert knight.health == 80


def test_heal_stops_at_max_health():
    knight = Knight("C001", "Aria")

    knight.heal(50)

    assert knight.health == 100


def test_take_damage_stops_at_zero():
    knight = Knight("C001", "Aria")

    knight.take_damage(500)

    assert knight.health == 0


def test_skill_without_energy():
    knight = Knight("C003", "Cora", health=120, energy=10)
    target = Mage("C002", "Bram")

    with pytest.raises(InsufficientEnergyError):
        knight.use_skill(target)

    assert knight.energy == 10
    assert target.health == 70


def test_amount_must_be_positive():
    knight = Knight("C001", "Aria")

    with pytest.raises(ValueError):
        knight.heal(-5)

    assert knight.health == 100


def test_rename_keeps_id_and_health():
    knight = Knight("C001", "Aria")
    knight.take_damage(20)

    knight.rename("Aria the Bold")

    assert knight.character_id == "C001"
    assert knight.health == 80
