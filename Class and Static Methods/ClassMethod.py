class Student:
    school = "Islamia College"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school


student = Student("Marwa")

print("Before:", student.school)

Student.change_school("University Campus")

print("After:", student.school)