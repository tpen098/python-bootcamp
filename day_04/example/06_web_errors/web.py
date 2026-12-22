from flask import Flask, abort, redirect, render_template, request

from models.company import create_sample_company

app = Flask(__name__)
company = create_sample_company()


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/employees/<employee_id>")
def show_employee(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        abort(404)

    return render_template("details.html", employee=employee)


@app.get("/employees")
def list_employees():
    return render_template("list.html", employees=company.items)


@app.post("/employees/<employee_id>/add-leave")
def add_leave(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        abort(404)

    try:
        employee.add_leave(int(request.form["days"]))
    except ValueError as error:
        page = render_template("details.html", employee=employee, error=error)
        return page, 400

    return redirect(f"/employees/{employee_id}")


@app.post("/employees/<employee_id>/take-leave")
def take_leave(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        abort(404)

    try:
        employee.take_leave(int(request.form["days"]))
    except ValueError as error:
        page = render_template("details.html", employee=employee, error=error)
        return page, 400

    return redirect(f"/employees/{employee_id}")


if __name__ == "__main__":
    app.run(debug=True)
