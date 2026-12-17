from desktop import EmployeeApp
from models.company import create_sample_company


def main():
    application = EmployeeApp(create_sample_company())
    application.run()


if __name__ == "__main__":
    main()
