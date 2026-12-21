from flask import Flask, redirect, render_template, request

from models.bank import create_sample_bank
from models.account import SavingsAccount

app = Flask(__name__)
bank = create_sample_bank()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/accounts")
def list_accounts():
    return render_template("list.html", accounts=bank.items)


@app.get("/accounts/new")
def new_account():
    return render_template("new.html")


@app.post("/accounts/new")
def create_account():
    account_number = request.form["account_number"].strip()
    if account_number == "new":
        return "Account number 'new' is reserved", 400

    owner = request.form["owner"]
    balance = int(request.form["balance"])

    bank.add(SavingsAccount(account_number, owner, balance))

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

    amount = int(request.form["amount"])
    account.deposit(amount)

    return redirect(f"/accounts/{number}")


@app.post("/accounts/<number>/withdraw")
def withdraw(number):
    account = bank.find(number)

    if account is None:
        return "Account not found", 404

    amount = int(request.form["amount"])
    account.withdraw(amount)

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

    account.rename(request.form["owner"])

    return redirect(f"/accounts/{number}")


@app.post("/accounts/<number>/delete")
def delete_account(number):
    bank.remove(number)

    return redirect("/accounts")


if __name__ == "__main__":
    app.run(debug=True)
