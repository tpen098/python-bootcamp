from flask import Flask, render_template

from models.company import create_sample_company

app = Flask(__name__)
company = create_sample_company()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/employees/<employee_id>")
def show_employee(employee_id):
    employee = company.find(employee_id)

    return render_template("details.html", employee=employee)


@app.get("/employees")
def list_employees():
    return render_template("list.html", employees=company.items)


if __name__ == "__main__":
    app.run(debug=True)
