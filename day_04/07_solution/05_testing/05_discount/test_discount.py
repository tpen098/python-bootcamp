import pytest

from discount import apply_discount


def test_twenty_percent():
    assert apply_discount(500, 20) == 400


def test_no_discount():
    assert apply_discount(500, 0) == 500


def test_percent_too_high():
    with pytest.raises(ValueError):
        apply_discount(500, 150)
