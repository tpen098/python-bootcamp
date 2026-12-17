import pytest

from models.company import create_sample_company
from models.employee import PartTimeEmployee


def test_find_returns_none_when_missing():
    company = create_sample_company()

    assert company.find("E999") is None


def test_duplicate_id_is_refused():
    company = create_sample_company()

    with pytest.raises(ValueError):
        company.add(PartTimeEmployee("E001", "Copy"))

    assert len(company.items) == 3


def test_remove_employee_without_leave():
    company = create_sample_company()

    company.remove("E003")

    assert company.find("E003") is None


def test_remove_employee_with_leave_is_refused():
    company = create_sample_company()

    with pytest.raises(ValueError):
        company.remove("E001")

    assert len(company.items) == 3
