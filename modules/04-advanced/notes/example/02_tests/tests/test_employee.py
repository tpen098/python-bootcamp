import pytest

from models.employee import FullTimeEmployee, PartTimeEmployee
from models.exceptions import InsufficientLeaveError, NegativeDaysError


def test_add_leave():
    employee = FullTimeEmployee("E001", "Ana Cruz", 15)

    employee.add_leave(5)

    assert employee.leave_days == 20


def test_take_leave():
    employee = FullTimeEmployee("E001", "Ana Cruz", 15)

    employee.take_leave(3)

    assert employee.leave_days == 12


def test_take_too_much_leave():
    employee = FullTimeEmployee("E001", "Ana Cruz", 15)

    with pytest.raises(InsufficientLeaveError):
        employee.take_leave(20)

    assert employee.leave_days == 15


def test_days_cannot_be_negative():
    employee = FullTimeEmployee("E001", "Ana Cruz", 15)

    with pytest.raises(NegativeDaysError):
        employee.add_leave(-2)

    assert employee.leave_days == 15


def test_pay_depends_on_type():
    assert FullTimeEmployee("E001", "Ana Cruz", daily_rate=1500).calculate_pay(2) == 3000
    assert PartTimeEmployee("E003", "Carla Diaz").calculate_pay(2) == 1200
