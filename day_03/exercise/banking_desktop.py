from abc import ABC, abstractmethod

from guizero import App, Box, ListBox, PushButton, Text, TextBox


class InsufficientFundsError(ValueError):
    pass


class BankAccount(ABC):
    def __init__(self, account_number, owner, balance=0):
        if not account_number.isalnum():
            raise ValueError("Account number must use only letters and digits")
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.account_number = account_number
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        total = amount + self.calculate_fee()

        if total > self._balance:
            raise InsufficientFundsError(f"Need PHP {total:,} but only PHP {self._balance:,} available")

        self._balance -= total

    @abstractmethod
    def calculate_fee(self):
        pass

    def __str__(self):
        return f"{self.account_number} {self.owner} (PHP {self._balance:,})"


class SavingsAccount(BankAccount):
    def calculate_fee(self):
        return 0


class CurrentAccount(BankAccount):
    def calculate_fee(self):
        return 15


class Bank:
    def __init__(self):
        self.items = []

    def add(self, account):
        if self.find(account.account_number) is not None:
            raise ValueError("Account already exists")

        self.items.append(account)

    def find(self, account_number):
        for account in self.items:
            if account.account_number == account_number:
                return account

        return None

    def remove(self, account_number):
        account = self.find(account_number)

        if account is None:
            raise ValueError("Account not found")

        if account.balance > 0:
            raise ValueError("Withdraw the remaining balance first")

        self.items.remove(account)


def create_sample_bank():
    bank = Bank()
    bank.add(SavingsAccount("A001", "Ana Reyes", 5000))
    bank.add(CurrentAccount("A002", "Ben Cruz", 1200))
    bank.add(SavingsAccount("A003", "Carla Diaz"))
    return bank


def read_amount(text):
    if not text.strip().isdecimal():
        raise ValueError("Amount must be a whole number")

    return int(text)


def action_button(master, text, command, grid, color="#2563eb"):
    button = PushButton(master, text=text, command=command, grid=grid, width=9)
    button.bg = color
    button.text_color = "white"
    return button


class BankingApp:
    def __init__(self, bank):
        self.bank = bank

        self.app = App(title="Personal Banking", width=640, height=360, bg="#f8fafc")
        Text(
            self.app, text="Personal Banking", size=18, bold=True,
            color="white", bg="#065f46", width="fill", height=2,
        )
        Box(self.app, width="fill", height=12)

        body = Box(self.app, layout="grid")
        self.account_list = ListBox(
            body, items=[], command=self.show_selected,
            width=220, height=220, grid=[0, 0],
        )
        self.account_list.bg = "white"

        details = Box(body, grid=[1, 0], align="top")
        self.details_text = Text(details, text="Select an account", size=13)
        Box(details, width="fill", height=8)

        inputs = Box(details, layout="grid")
        Text(inputs, text="Amount", grid=[0, 0])
        self.amount_box = TextBox(inputs, width=10, grid=[1, 0])
        Box(details, width="fill", height=8)

        buttons = Box(details, layout="grid")
        action_button(buttons, "Deposit", self.deposit, [0, 0])
        action_button(buttons, "Withdraw", self.withdraw, [1, 0])
        action_button(buttons, "Close", self.close, [2, 0], color="#dc2626")

        self.refresh()

    def selected_account(self):
        if self.account_list.value is None:
            return None

        number = self.account_list.value.split()[0]
        return self.bank.find(number)

    def show_selected(self):
        # TODO: Show the selected account's owner, number, balance, and withdrawal fee
        pass

    def refresh(self):
        selected = self.account_list.value
        self.account_list.clear()

        for account in self.bank.items:
            self.account_list.append(str(account))
            if selected and selected.split()[0] == account.account_number:
                self.account_list.value = str(account)

        self.show_selected()

    def deposit(self):
        # TODO: Read the amount, call deposit(), show any ValueError with app.error()
        self.refresh()

    def withdraw(self):
        # TODO: Read the amount, call withdraw(), show any ValueError with app.error()
        self.refresh()

    def close(self):
        # TODO: Call bank.remove() with the account number, show any ValueError with app.error()
        self.refresh()

    def run(self):
        self.app.display()


def main():
    application = BankingApp(create_sample_bank())
    application.run()


main()
