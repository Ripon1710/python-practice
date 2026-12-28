class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def describe(self):
        print(self.name + " costs " + str(self.price) + " yen")
    def total(self, count):
        return self.price * count
p1 = Product("Coffee", 150)
p2 = Product("Tea", 100)
p1.describe()
p2.describe()
print("Total: ", p1.total(4), "yen")