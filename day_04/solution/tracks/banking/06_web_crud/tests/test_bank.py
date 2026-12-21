import pytest

from models.account import SavingsAccount
from models.bank import create_sample_bank


def test_find_returns_none_when_missing():
    bank = create_sample_bank()

    assert bank.find("A999") is None


def test_duplicate_number_is_refused():
    bank = create_sample_bank()

    with pytest.raises(ValueError):
        bank.add(SavingsAccount("A001", "Copy"))

    assert len(bank.items) == 3


def test_close_empty_account():
    bank = create_sample_bank()

    bank.remove("A003")

    assert bank.find("A003") is None


def test_close_account_with_money_is_refused():
    bank = create_sample_bank()

    with pytest.raises(ValueError):
        bank.remove("A001")

    assert len(bank.items) == 3
