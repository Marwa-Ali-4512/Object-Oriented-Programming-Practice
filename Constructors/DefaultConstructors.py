class Student:
    def __init__(self):
        self.name = "Marwa"
        self.age = 21

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student = Student()
student.display()