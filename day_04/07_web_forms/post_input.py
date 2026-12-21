from flask import Flask, redirect, render_template, request


class Employee:
    def __init__(self, name, leave_days):
        self.name = name
        self.leave_days = leave_days

    def add_leave(self, days):
        self.leave_days += days


app = Flask(__name__)
ana = Employee("Ana Cruz", 15)


@app.get("/")
def home():
    return render_template("post_input.html", employee=ana)


@app.post("/add-leave")
def add_leave():
    print(request.form)
    days = int(request.form["days"])
    ana.add_leave(days)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
