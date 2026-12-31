class Employee:
    def __init__(self):
        print("Employee created")


employee1 = Employee()
employee1.name = "Richard"
employee1.employee_id = "E001"
print(employee1.name, employee1.employee_id)

employee2 = Employee()
employee2.name = "Jelly"
employee2.employee_id = "E002"
print(employee2.name, employee2.employee_id)
