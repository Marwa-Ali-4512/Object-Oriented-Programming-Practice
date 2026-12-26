class Student:
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)


student1 = Student("Marwa", 20, "BSCS")
student2 = Student("Ali", 21, "BSCS")

student1.display_info()
print()
student2.display_info()