from flask import Flask, redirect, render_template, request


class Account:
    def __init__(self, username: str, password: str, name: str, bio: str = ""):
        self.username = username
        self.password = password
        self.name = name
        self.bio = bio

    def update_profile(self, name: str, bio: str):
        if not name.strip():
            raise ValueError("Name cannot be empty")

        self.name = name.strip()
        self.bio = bio.strip()


class Accounts:
    def __init__(self):
        self.accounts = {}
        self.current = None

    def add(self, account: Account):
        self.accounts[account.username] = account

    def log_in(self, username: str, password: str):
        account = self.accounts.get(username)

        if account is None or account.password != password:
            raise ValueError("Wrong username or password")

        self.current = account

    def log_out(self):
        self.current = None


app = Flask(__name__)
accounts = Accounts()
accounts.add(Account("ana", "cruz123", "Ana Cruz", "Learning Python one lab at a time"))
accounts.add(Account("ben", "reyes456", "Ben Reyes"))


@app.get("/")
def home():
    if accounts.current is not None:
        return redirect("/profile")

    return render_template("login.html")


@app.post("/login")
def log_in():
    try:
        accounts.log_in(request.form["username"], request.form["password"])
    except ValueError as error:
        return render_template("login.html", error=error)

    return redirect("/profile")


@app.get("/profile")
def show_profile():
    if accounts.current is None:
        return redirect("/")

    return render_template("profile.html", account=accounts.current)


@app.post("/profile")
def update_profile():
    if accounts.current is None:
        return redirect("/")

    try:
        accounts.current.update_profile(request.form["name"], request.form["bio"])
    except ValueError as error:
        return render_template("profile.html", account=accounts.current, error=error)

    return redirect("/profile")


@app.post("/logout")
def log_out():
    accounts.log_out()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
