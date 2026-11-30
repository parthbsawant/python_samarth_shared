class Vehicle:

#self --> it refers to the current object of the class
    def __init__(self, brand, model, colour, price):
        self.brand = brand
        self.model = model
        self.colour = colour
        self.price = price

    def get_price(self):
        return self.price

    def get_brand(self):
        return self.brand

    def set_price(self, newPrice):
        return self.price
    
car1 = Vehicle("Suzuki", "dzire", "Blue", 100000)

car2 = Vehicle("bmw", "m3", "white", 8000000)

print(car1.brand)
print(car2.brand)
print("------------------------------------")
print(car1.model)
print(car2.model)
print("------------------------------------")
print(car1.colour)
print(car2.colour)
print("------------------------------------")
print(car1.price)
print(car2.price)

print(car1.get_price())
print(car1.get_brand())
print(car1.get_price_with_gst())

#A constructor allows us to create the object and also pass the 
# values while creating the object itslef


