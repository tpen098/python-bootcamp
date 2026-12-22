import pytest

from transfer import Account


def make_accounts():
    return Account("Ana", 1_000), Account("Ben", 200)


def test_moves_the_money():
    ana, ben = make_accounts()

    ana.transfer(ben, 300)

    assert ana.balance == 700
    assert ben.balance == 500


def test_whole_balance():
    ana, ben = make_accounts()

    ana.transfer(ben, 1_000)

    assert ana.balance == 0


def test_rejects_negative_amount():
    ana, ben = make_accounts()

    with pytest.raises(ValueError):
        ana.transfer(ben, -50)

    assert ana.balance == 1_000
    assert ben.balance == 200


def test_rejects_too_much():
    ana, ben = make_accounts()

    with pytest.raises(ValueError):
        ana.transfer(ben, 1_001)

    assert ana.balance == 1_000
    assert ben.balance == 200


def test_rejects_same_account():
    ana, _ = make_accounts()

    with pytest.raises(ValueError):
        ana.transfer(ana, 100)

    assert ana.balance == 1_000
