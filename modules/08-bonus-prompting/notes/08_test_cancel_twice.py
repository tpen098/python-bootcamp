import pytest

from leave import Employee


def test_cancel_twice():
    employee = Employee("Ana Cruz", 15)
    employee.take_leave(5)
    employee.cancel_leave(5)

    with pytest.raises(ValueError):
        employee.cancel_leave(5)

    assert employee.leave_days == 15
