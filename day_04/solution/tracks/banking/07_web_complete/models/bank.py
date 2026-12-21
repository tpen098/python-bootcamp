"""The bank that keeps every account."""

from models.account import BankAccount, CurrentAccount, SavingsAccount


class Bank:
    """Keeps accounts by number and checks the rules for opening and closing them."""

    def __init__(self) -> None:
        self.items = []

    def add(self, account: BankAccount) -> None:
        if self.find(account.account_number) is not None:
            raise ValueError("Account already exists")

        self.items.append(account)

    def find(self, number: str) -> BankAccount | None:
        """Return the account with this number, or None."""
        for account in self.items:
            if account.account_number == number:
                return account

        return None

    def remove(self, number: str) -> None:
        """Close an account that has a zero balance."""
        account = self.find(number)

        if account is None:
            raise ValueError("Account not found")

        if account.balance > 0:
            raise ValueError("Withdraw the remaining balance first")

        self.items.remove(account)


def create_sample_bank() -> Bank:
    bank = Bank()
    bank.add(SavingsAccount("A001", "Ana Reyes", 5000))
    bank.add(CurrentAccount("A002", "Ben Cruz", 1200))
    bank.add(SavingsAccount("A003", "Carla Diaz", 0))
    return bank
