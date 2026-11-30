class Vehicle:

#self --> it refers to the current object of the class
    def __init__(self, brand, model, colour):
        self.brand = brand
        self.model = model
        self.colour = colour

car1 = Vehicle("Suzuki", "dzire", "Blue")

car2 = Vehicle("bmw", "m3", "white")

print(car1.brand)
print(car2.brand)
print("------------------------------------")
print(car1.model)
print(car2.model)
print("------------------------------------")
print(car1.colour)
print(car2.colour)

#A constructor allows us to create the object and also pass the 
# values while creating the object itslef


