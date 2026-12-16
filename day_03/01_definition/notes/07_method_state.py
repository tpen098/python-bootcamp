class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
        self.tasks = []

    def work(self, task):
        self.tasks.append(task)


employee1 = Employee("Richard", "E001")
employee2 = Employee("Jelly", "E002")

employee1.work("slides")
employee1.work("handouts")
employee2.work("the report")

print(employee1.tasks)
print(employee2.tasks)
