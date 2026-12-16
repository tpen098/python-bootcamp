class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
        self.tasks = []

    def work(self, task):
        self.tasks.append(task)


class Recruiter(Employee):
    def recruit(self, name):
        self.work(f"Recruit {name}")


class Developer(Employee):
    def code(self, feature):
        self.work(f"Code {feature}")


class Manager(Employee):
    def manage(self, team):
        self.work(f"Manage {team}")


recruiter = Recruiter("Ana", "E101")
developer = Developer("Ben", "E102")
manager = Manager("Cris", "E103")

recruiter.recruit("Dan")
developer.code("login page")
manager.manage("web team")

for employee in [recruiter, developer, manager]:
    print(employee.name, employee.tasks)
