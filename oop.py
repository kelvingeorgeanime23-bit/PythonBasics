print("======================================")
# OBJECT ORIENTED PROGRAMMING

class Car:
    # attributes: what makes that car
    # color = "black"
    # brand = "Dodge Demon"
    # engine_type = "BW horse power"
    # year = 2021

    def __init__(self, color, brand, engine_type, year):
        self.color = color
        self.brand = brand
        self.engine_type = engine_type
        self.year = year
         
        # methods: what the car does(actions)
    def drivecar(self):
        print("Driving the car")

    def honkcar(self):
        print("The car honks Beep! Beep!")

    def getdetails(self):
        print(f"The  car brand: {self.brand} of color: {self.color} was founded in the year: {self.year} and it's engine type is: {self.engine_type} ")

my_car = Car("Red", "BMW Rosewood", "Ferrari Hp", 2019)

print(my_car.color)
my_car.honkcar()

my_car.getdetails()
print("======================================")



# INHERITANCE




