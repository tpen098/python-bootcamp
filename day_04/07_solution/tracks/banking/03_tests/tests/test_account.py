import pytest

from models.account import CurrentAccount, SavingsAccount
from models.exceptions import InsufficientFundsError


def test_deposit_into_empty_account():
    account = SavingsAccount("A003", "Carla Diaz", 0)

    account.deposit(500)

    assert account.balance == 500


def test_withdraw_charges_the_fee():
    account = CurrentAccount("A002", "Ben Cruz", 1200)

    account.withdraw(100)

    assert account.balance == 1085


def test_withdraw_more_than_balance():
    account = CurrentAccount("A002", "Ben Cruz", 1200)

    with pytest.raises(InsufficientFundsError):
        account.withdraw(5000)

    assert account.balance == 1200


def test_negative_amounts_are_refused():
    account = SavingsAccount("A001", "Ana Reyes", 5000)

    with pytest.raises(ValueError):
        account.deposit(-100)
    with pytest.raises(ValueError):
        account.withdraw(-100)

    assert account.balance == 5000


def test_rename_keeps_number_and_balance():
    account = SavingsAccount("A001", "Ana Reyes", 5000)

    account.rename("Ana Cruz")

    assert account.account_number == "A001"
    assert account.balance == 5000
