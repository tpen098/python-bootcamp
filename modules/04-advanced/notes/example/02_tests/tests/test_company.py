import pytest

from models.company import Company
from models.employee import FullTimeEmployee, PartTimeEmployee


def test_find_returns_none_when_missing():
    company = Company()

    assert company.find("E999") is None


def test_duplicate_id_is_refused():
    company = Company()
    company.add(FullTimeEmployee("E001", "Ana Cruz", 15))

    with pytest.raises(ValueError):
        company.add(PartTimeEmployee("E001", "Copy"))

    assert len(company.items) == 1


def test_remove_employee_without_leave():
    company = Company()
    company.add(PartTimeEmployee("E003", "Carla Diaz"))

    company.remove("E003")

    assert company.find("E003") is None


def test_remove_employee_with_leave_is_refused():
    company = Company()
    company.add(FullTimeEmployee("E001", "Ana Cruz", 15))

    with pytest.raises(ValueError):
        company.remove("E001")

    assert len(company.items) == 1
