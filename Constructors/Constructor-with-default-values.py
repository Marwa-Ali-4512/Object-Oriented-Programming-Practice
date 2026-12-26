class Product:
    def __init__(self, name="Unknown", price=0):
        self.name = name
        self.price = price

    def display(self):
        print("Product:", self.name)
        print("Price:", self.price)


product1 = Product()
product2 = Product("Laptop", 85000)

product1.display()
product2.display()