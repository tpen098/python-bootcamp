class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
        self.tasks = []

    def work(self, task):
        self.tasks.append(task)


# TODO: Recruiter inherits from Employee. recruit(name) adds "Recruit <name>" as a task
# TODO: Developer inherits from Employee. code(feature) adds "Code <feature>" as a task
# TODO: Manager inherits from Employee. manage(team) adds "Manage <team>" as a task


recruiter = Recruiter("Ana", "E101")
developer = Developer("Ben", "E102")
manager = Manager("Cris", "E103")

recruiter.recruit("Dan")
developer.code("login page")
manager.manage("web team")

for employee in [recruiter, developer, manager]:
    print(employee.name, employee.tasks)
