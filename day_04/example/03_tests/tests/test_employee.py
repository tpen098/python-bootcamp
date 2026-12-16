import pytest

from models.employee import FullTimeEmployee, PartTimeEmployee
from models.exceptions import InsufficientLeaveError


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


def test_days_must_be_positive():
    employee = FullTimeEmployee("E001", "Ana Cruz", 15)

    with pytest.raises(ValueError):
        employee.add_leave(0)

    assert employee.leave_days == 15


def test_rename_keeps_id():
    employee = FullTimeEmployee("E001", "Ana Cruz", 15)

    employee.rename("Ana Reyes")

    assert employee.name == "Ana Reyes"
    assert employee.employee_id == "E001"


def test_pay_depends_on_type():
    assert FullTimeEmployee("E001", "Ana Cruz", daily_rate=1500.0).calculate_pay(2) == 3000.0
    assert PartTimeEmployee("E003", "Carla Diaz").calculate_pay(2) == 1200
