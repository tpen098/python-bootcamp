class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def introduce(self):
        return f"I'm {self.first_name} {self.last_name}!"


class Student(Person):
    def __init__(self, first_name, last_name, level):
        self.first_name = first_name
        self.last_name = last_name
        self.level = level

    def introduce(self):
        return super().introduce() + f" I'm in level {self.level}."

    def study(self):
        print("Now studying")


student = Student("Juan", "Santos", 3)
print(student.introduce())
student.study()
