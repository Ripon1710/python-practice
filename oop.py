class Person:
    def __init__(self, name, city):
        
        self.name = name 
        self.city = city
    def greet(self):
            print("Hello, I am " + self.name)

p1 = Person("Ripon", "Kobe")
print(p1.name)
print(p1.city)

p2 = Person("Showrov", "Nara")
print(p2.name)
print(p2.city)
print(p1.name)
p1.greet()
p2.greet()