from flask import Flask, redirect, render_template, request


class Account:
    def __init__(self, username, password, name, bio=""):
        self.username = username
        self.password = password
        self.name = name
        self.bio = bio

    def update_profile(self, name, bio):
        """TODO: Save the new name and bio; raise ValueError("Name cannot be empty") for a blank name"""


class Accounts:
    def __init__(self):
        self.accounts = {}
        self.current = None

    def add(self, account):
        """TODO: Store account under its username"""

    def log_in(self, username, password):
        """TODO: Make the matching account current

        Raise ValueError("Wrong username or password") if the username is unknown or the password differs
        """

    def log_out(self):
        """TODO: Clear the current account"""


app = Flask(__name__)
# TODO: Make Accounts called accounts with two sample accounts:
# TODO: ana, password cruz123, named Ana Cruz with the bio "Learning Python one lab at a time"
# TODO: ben, password reyes456, named Ben Reyes with no bio


@app.get("/")
def home():
    # TODO: Go to "/profile" when someone is logged in, otherwise show login.html
    pass


@app.post("/login")
def log_in():
    # TODO: Log in with the username and password from the form, then go to "/profile"
    # TODO: Show login.html with the error message when log_in raises ValueError
    pass


@app.get("/profile")
def show_profile():
    # TODO: Go back to "/" when nobody is logged in, otherwise show profile.html with the current account
    pass


# TODO: POST "/profile" saves the name and bio from the form, then goes back to "/profile"
# TODO: Show profile.html with the error message when update_profile raises ValueError

# TODO: POST "/logout" logs out, then goes back to "/"


if __name__ == "__main__":
    app.run(debug=True)

# Challenge: Add a sign-up page that creates a new account
# Challenge: Use Flask sessions (see day_04/bonus/sessions) so two browsers can log in as different people
