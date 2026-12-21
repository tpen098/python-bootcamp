from flask import Flask, redirect, render_template, request

from models.bank import create_sample_bank

app = Flask(__name__)
bank = create_sample_bank()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/accounts")
def list_accounts():
    return render_template("list.html", accounts=bank.items)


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


if __name__ == "__main__":
    app.run(debug=True)
