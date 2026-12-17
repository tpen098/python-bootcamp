from flask import Flask, redirect, render_template, request

from models.company import create_sample_company
from models.employee import FullTimeEmployee

app = Flask(__name__)
company = create_sample_company()


def read_number(field):
    text = request.form.get(field, "").strip()

    if not text.isdecimal():
        label = field.replace("_", " ").capitalize()
        raise ValueError(f"{label} must be a whole number")

    return int(text)


def render_details(employee, error):
    page = render_template("details.html", employee=employee, error=str(error))
    return page, 400


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/employees")
def list_employees():
    return render_template("list.html", employees=company.items)


@app.get("/employees/new")
def new_employee():
    return render_template("new.html", form={})


@app.post("/employees/new")
def create_employee():
    employee_id = request.form.get("employee_id", "").strip()

    try:
        if employee_id == "new":
            raise ValueError("Employee ID 'new' is reserved")

        name = request.form.get("name", "")
        leave_days = read_number("leave_days")
        company.add(FullTimeEmployee(employee_id, name, leave_days))
    except ValueError as error:
        return render_template("new.html", form=request.form, error=str(error)), 400

    return redirect(f"/employees/{employee_id}")


@app.get("/employees/<employee_id>")
def show_employee(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        return "Employee not found", 404

    return render_template("details.html", employee=employee)


@app.post("/employees/<employee_id>/add-leave")
def add_leave(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        return "Employee not found", 404

    try:
        days = read_number("days")
        employee.add_leave(days)
    except ValueError as error:
        return render_details(employee, error)

    return redirect(f"/employees/{employee_id}")


@app.post("/employees/<employee_id>/take-leave")
def take_leave(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        return "Employee not found", 404

    try:
        days = read_number("days")
        employee.take_leave(days)
    except ValueError as error:
        return render_details(employee, error)

    return redirect(f"/employees/{employee_id}")


@app.get("/employees/<employee_id>/edit")
def edit_employee(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        return "Employee not found", 404

    return render_template("edit.html", employee=employee)


@app.post("/employees/<employee_id>/edit")
def update_employee(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        return "Employee not found", 404

    try:
        employee.rename(request.form.get("name", ""))
    except ValueError as error:
        return render_template("edit.html", employee=employee, error=str(error)), 400

    return redirect(f"/employees/{employee_id}")


@app.post("/employees/<employee_id>/delete")
def delete_employee(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        return "Employee not found", 404

    try:
        company.remove(employee_id)
    except ValueError as error:
        return render_details(employee, error)

    return redirect("/employees")


if __name__ == "__main__":
    app.run(debug=True)
