class Department:
    def __init__(self, name):
        self.name = name


class Student:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def display(self):
        print("Student:", self.name)
        print("Department:", self.department.name)


department = Department("Computer Science")
student = Student("Marwa", department)

student.display()