import sqlite3


class Employee:
    def __init__(self, employee_id, name, leave_days=0):
        self.employee_id = employee_id
        self.name = name
        self.leave_days = leave_days

    def __str__(self):
        return f"{self.employee_id} {self.name} ({self.leave_days} days)"


class Company:
    def __init__(self, path):
        self.path = path
        self.run("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                leave_days INTEGER NOT NULL
            )
        """)

    def run(self, query, values=()):
        connection = sqlite3.connect(self.path)
        try:
            rows = connection.execute(query, values).fetchall()
            connection.commit()
            return rows
        finally:
            connection.close()

    @property
    def items(self):
        return [Employee(*row) for row in self.run("SELECT * FROM employees")]

    def find(self, code):
        rows = self.run("SELECT * FROM employees WHERE employee_id = ?", (code,))
        return Employee(*rows[0]) if rows else None

    def add(self, employee):
        if self.find(employee.employee_id) is not None:
            raise ValueError("Employee already exists")

        self.run(
            "INSERT INTO employees VALUES (?, ?, ?)",
            (employee.employee_id, employee.name, employee.leave_days),
        )

    def save(self, employee):
        self.run(
            "UPDATE employees SET name = ?, leave_days = ? WHERE employee_id = ?",
            (employee.name, employee.leave_days, employee.employee_id),
        )

    def remove(self, code):
        if self.find(code) is None:
            raise ValueError("Employee not found")

        self.run("DELETE FROM employees WHERE employee_id = ?", (code,))


company = Company("saved_company.db")

if company.find("E001") is None:
    company.add(Employee("E001", "Ana Cruz", 15))

ana = company.find("E001")
ana.leave_days -= 1
company.save(ana)

for employee in company.items:
    print(employee)
