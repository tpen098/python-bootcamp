import pytest

from wallet import Wallet


def test_spend():
    wallet = Wallet(1000)

    wallet.spend(250)

    assert wallet.amount == 750


def test_spend_too_much():
    wallet = Wallet(1000)

    with pytest.raises(ValueError):
        wallet.spend(5000)

    assert wallet.amount == 1000
