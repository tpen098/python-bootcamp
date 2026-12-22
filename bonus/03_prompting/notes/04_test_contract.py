import pytest

from leave import Employee


def test_cancel_returns_days():
    employee = Employee("Ana Cruz", 15)
    employee.take_leave(5)

    employee.cancel_leave(2)

    assert employee.leave_days == 12


def test_cancel_more_than_taken():
    employee = Employee("Ana Cruz", 15)
    employee.take_leave(5)

    with pytest.raises(ValueError):
        employee.cancel_leave(6)

    assert employee.leave_days == 10
