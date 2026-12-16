import pytest

from models.inventory import create_sample_inventory
from models.product import DigitalProduct


def test_find_returns_none_when_missing():
    inventory = create_sample_inventory()

    assert inventory.find("P999") is None


def test_duplicate_code_is_refused():
    inventory = create_sample_inventory()

    with pytest.raises(ValueError):
        inventory.add(DigitalProduct("P001", "Copy"))

    assert len(inventory.items) == 3


def test_remove_product_without_stock():
    inventory = create_sample_inventory()

    inventory.remove("P003")

    assert inventory.find("P003") is None


def test_remove_product_with_stock_is_refused():
    inventory = create_sample_inventory()

    with pytest.raises(ValueError):
        inventory.remove("P001")

    assert len(inventory.items) == 3
