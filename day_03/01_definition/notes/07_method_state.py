class Employee:
    def __init__(self):
        self.tasks = []

    def work(self, task):
        self.tasks.append(task)


richard = Employee()
jelly = Employee()

richard.work("slides")
jelly.work("report")
print(richard.tasks, jelly.tasks)
