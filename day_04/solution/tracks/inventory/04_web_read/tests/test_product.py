import pytest

from models.exceptions import InsufficientStockError
from models.product import DigitalProduct, PhysicalProduct


def test_restock():
    product = PhysicalProduct("P001", "Keyboard", 10)

    product.restock(5)

    assert product.stock == 15


def test_sell():
    product = PhysicalProduct("P001", "Keyboard", 10)

    product.sell(3)

    assert product.stock == 7


def test_insufficient_stock():
    product = PhysicalProduct("P001", "Keyboard", 10)

    with pytest.raises(InsufficientStockError):
        product.sell(20)

    assert product.stock == 10


def test_zero_quantity_is_refused():
    product = PhysicalProduct("P001", "Keyboard", 10)

    with pytest.raises(ValueError):
        product.restock(0)

    assert product.stock == 10


def test_delivery_fee_depends_on_type():
    assert PhysicalProduct("P001", "Keyboard", weight=1.2).calculate_delivery_fee(2) == 98.0
    assert DigitalProduct("P003", "Font Pack").calculate_delivery_fee(2) == 0
