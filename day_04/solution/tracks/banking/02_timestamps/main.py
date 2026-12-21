from desktop import BankingApp
from models.bank import create_sample_bank


def main():
    application = BankingApp(create_sample_bank())
    application.run()


if __name__ == "__main__":
    main()
