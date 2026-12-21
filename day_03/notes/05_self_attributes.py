class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id


employee1 = Employee("Richard", "E001")
employee2 = Employee("Jelly", "E002")

print(employee1.name, employee1.employee_id)
print(employee2.name, employee2.employee_id)
