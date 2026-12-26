class Student:
    def __init__(self):
        self.name = "Marwa"       # Public
        self._age = 20            # Protected
        self.__marks = 90         # Private

    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)


student = Student()
student.display()