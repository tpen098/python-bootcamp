from guizero import App, Box, ListBox, PushButton, Text, TextBox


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

        form = Box(details, layout="grid")
        Text(form, text="Amount", grid=[0, 0])
        self.amount_box = TextBox(form, width=10, grid=[1, 0])
        action_button(form, "Deposit", self.deposit, [2, 0])
        action_button(form, "Withdraw", self.withdraw, [3, 0])

        Text(form, text="New owner", grid=[0, 1])
        self.owner_box = TextBox(form, width=10, grid=[1, 1])
        action_button(form, "Rename", self.rename, [2, 1])
        action_button(form, "Close", self.close, [3, 1], color="#dc2626")

        self.refresh()

    def selected_account(self):
        if self.account_list.value is None:
            return None

        number = self.account_list.value.split()[0]
        return self.bank.find(number)

    def show_selected(self):
        account = self.selected_account()

        if account is None:
            self.details_text.value = "Select an account"
            return

        self.details_text.value = (
            f"{account.owner}\n"
            f"Number: {account.account_number}\n"
            f"Balance: PHP {account.balance:,}\n"
            f"Withdrawal fee: PHP {account.calculate_fee()}"
        )

        if account.history:
            self.details_text.value += f"\nLast: {account.history[-1]}"

    def refresh(self):
        selected = self.account_list.value
        self.account_list.clear()

        for account in self.bank.items:
            self.account_list.append(str(account))
            if selected and selected.split()[0] == account.account_number:
                self.account_list.value = str(account)

        self.show_selected()

    def deposit(self):
        account = self.selected_account()

        if account is None:
            self.app.warn("Deposit", "Select an account first")
            return

        try:
            amount = read_amount(self.amount_box.value)
            account.deposit(amount)
        except ValueError as error:
            self.app.error("Deposit failed", str(error))

        self.refresh()

    def withdraw(self):
        account = self.selected_account()

        if account is None:
            self.app.warn("Withdraw", "Select an account first")
            return

        try:
            amount = read_amount(self.amount_box.value)
            account.withdraw(amount)
        except ValueError as error:
            self.app.error("Withdraw failed", str(error))

        self.refresh()

    def rename(self):
        account = self.selected_account()

        if account is None:
            self.app.warn("Rename", "Select an account first")
            return

        try:
            account.rename(self.owner_box.value)
        except ValueError as error:
            self.app.error("Rename failed", str(error))

        self.refresh()

    def close(self):
        account = self.selected_account()

        if account is None:
            self.app.warn("Close", "Select an account first")
            return

        try:
            self.bank.remove(account.account_number)
        except ValueError as error:
            self.app.error("Close failed", str(error))

        self.refresh()

    def run(self):
        self.app.display()
