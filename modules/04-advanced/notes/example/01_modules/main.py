from desktop import EmployeeApp
from models.company import Company
from models.employee import FullTimeEmployee, PartTimeEmployee


def main():
    company = Company()
    company.add(FullTimeEmployee("E001", "Ana Cruz", 15, daily_rate=1500))
    company.add(FullTimeEmployee("E002", "Ben Santos", 10))
    company.add(PartTimeEmployee("E003", "Carla Diaz"))
    EmployeeApp(company).run()


if __name__ == "__main__":
    main()
