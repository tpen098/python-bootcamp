from flask import Flask, redirect, render_template, request


class Employee:
    def __init__(self, name, leave_days):
        self.name = name
        self.leave_days = leave_days

    def add_leave(self, days):
        self.leave_days += days

    def take_leave(self, days):
        self.leave_days -= days


app = Flask(__name__)
ana = Employee("Ana Cruz", 15)


@app.get("/")
def home():
    return render_template("two_forms.html", employee=ana)


@app.post("/add-leave")
def add_leave():
    ana.add_leave(int(request.form["days"]))
    return redirect("/")


@app.post("/take-leave")
def take_leave():
    ana.take_leave(int(request.form["days"]))
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
