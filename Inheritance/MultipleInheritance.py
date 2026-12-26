class Father:
    def father_skill(self):
        print("Father knows gardening.")


class Mother:
    def mother_skill(self):
        print("Mother knows cooking.")


class Child(Father, Mother):
    def child_skill(self):
        print("Child knows programming.")


child = Child()
child.father_skill()
child.mother_skill()
child.child_skill()