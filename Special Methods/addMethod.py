class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)


num1 = Number(15)
num2 = Number(25)

result = num1 + num2

print("Result:", result.value)