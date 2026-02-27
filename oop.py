class Car:
    def __init__(self, brand, year, color):
        self.brand = brand
        self.year = year
        self.color = color

    def drive(self):
        print(f"My car is a {self.brand}, it was made in {self.year}, and its color is {self.color}.")

person1 = Car("BMW", 2020, "Red")
person1.drive() 
    