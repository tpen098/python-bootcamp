class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def work(self, task):
        print(f"{self.name} is working on {task}")


employee1 = Employee("Richard", "E001")
employee2 = Employee("Jelly", "E002")

employee1.work("slides")
employee2.work("the report")
