from flask import Flask, redirect, render_template, request

from models.bank import create_sample_bank
from models.account import SavingsAccount

app = Flask(__name__)
bank = create_sample_bank()


def read_number(field):
    text = request.form.get(field, "").strip()

    if not text.isdecimal():
        label = field.replace("_", " ").capitalize()
        raise ValueError(f"{label} must be a whole number")

    return int(text)


def render_details(account, error):
    page = render_template("details.html", account=account, error=str(error))
    return page, 400


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/accounts")
def list_accounts():
    return render_template("list.html", accounts=bank.items)


@app.get("/accounts/new")
def new_account():
    return render_template("new.html", form={})


@app.post("/accounts/new")
def create_account():
    account_number = request.form.get("account_number", "").strip()

    try:
        if account_number == "new":
            raise ValueError("Account number 'new' is reserved")

        owner = request.form.get("owner", "")
        balance = read_number("balance")
        bank.add(SavingsAccount(account_number, owner, balance))
    except ValueError as error:
        return render_template("new.html", form=request.form, error=str(error)), 400

    return redirect(f"/accounts/{account_number}")


@app.get("/accounts/<number>")
def show_account(number):
    account = bank.find(number)

    if account is None:
        return "Account not found", 404

    return render_template("details.html", account=account)


@app.post("/accounts/<number>/deposit")
def deposit(number):
    account = bank.find(number)

    if account is None:
        return "Account not found", 404

    try:
        amount = read_number("amount")
        account.deposit(amount)
    except ValueError as error:
        return render_details(account, error)

    return redirect(f"/accounts/{number}")


@app.post("/accounts/<number>/withdraw")
def withdraw(number):
    account = bank.find(number)

    if account is None:
        return "Account not found", 404

    try:
        amount = read_number("amount")
        account.withdraw(amount)
    except ValueError as error:
        return render_details(account, error)

    return redirect(f"/accounts/{number}")


@app.get("/accounts/<number>/edit")
def edit_account(number):
    account = bank.find(number)

    if account is None:
        return "Account not found", 404

    return render_template("edit.html", account=account)


@app.post("/accounts/<number>/edit")
def update_account(number):
    account = bank.find(number)

    if account is None:
        return "Account not found", 404

    try:
        account.rename(request.form.get("owner", ""))
    except ValueError as error:
        return render_template("edit.html", account=account, error=str(error)), 400

    return redirect(f"/accounts/{number}")


@app.post("/accounts/<number>/delete")
def delete_account(number):
    account = bank.find(number)

    if account is None:
        return "Account not found", 404

    try:
        bank.remove(number)
    except ValueError as error:
        return render_details(account, error)

    return redirect("/accounts")


if __name__ == "__main__":
    app.run(debug=True)
