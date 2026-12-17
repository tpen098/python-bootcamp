from flask import Flask, redirect, render_template, request

from models.company import create_sample_company
from models.employee import FullTimeEmployee

app = Flask(__name__)
company = create_sample_company()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/employees")
def list_employees():
    return render_template("list.html", employees=company.items)


@app.get("/employees/new")
def new_employee():
    return render_template("new.html")


@app.post("/employees/new")
def create_employee():
    employee_id = request.form["employee_id"].strip()
    if employee_id == "new":
        return "Employee ID 'new' is reserved", 400

    name = request.form["name"]
    leave_days = int(request.form["leave_days"])

    company.add(FullTimeEmployee(employee_id, name, leave_days))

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

    days = int(request.form["days"])
    employee.add_leave(days)

    return redirect(f"/employees/{employee_id}")


@app.post("/employees/<employee_id>/take-leave")
def take_leave(employee_id):
    employee = company.find(employee_id)

    if employee is None:
        return "Employee not found", 404

    days = int(request.form["days"])
    employee.take_leave(days)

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

    employee.rename(request.form["name"])

    return redirect(f"/employees/{employee_id}")


@app.post("/employees/<employee_id>/delete")
def delete_employee(employee_id):
    company.remove(employee_id)

    return redirect("/employees")


if __name__ == "__main__":
    app.run(debug=True)
