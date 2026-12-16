class Employee:
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name


class Team:
    def __init__(self):
        self.items = []

    def add(self, employee):
        if self.find(employee.employee_id) is not None:
            raise ValueError("Employee already exists")

        self.items.append(employee)

    def find(self, employee_id):
        for employee in self.items:
            if employee.employee_id == employee_id:
                return employee

        return None

    def remove(self, employee_id):
        employee = self.find(employee_id)

        if employee is None:
            raise ValueError("Employee not found")

        self.items.remove(employee)


team = Team()
team.add(Employee("E001", "Richard"))
team.add(Employee("E002", "Jelly"))

print(team.find("E002").name)
print(team.find("E999"))

team.remove("E001")
print(len(team.items))
