class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)


employee1 = Employee("Ahmed", 50000)
employee2 = Employee("Sara", 60000)

employee1.display()
employee2.display()