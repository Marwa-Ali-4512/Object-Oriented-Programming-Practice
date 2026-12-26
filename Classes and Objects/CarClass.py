class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def start(self):
        print(self.brand, self.model, "is starting.")


car1 = Car("Toyota", "Corolla", 2024)
car1.start()