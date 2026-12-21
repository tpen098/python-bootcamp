class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def introduce(self):
        return f"I'm {self.first_name} {self.last_name}!"


class Student:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def introduce(self):
        return f"I'm {self.first_name} {self.last_name}!"

    def study(self):
        print("Now studying")


student = Student("Juan", "Santos")
print(student.introduce())
student.study()
