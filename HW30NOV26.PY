# 1. Create a class named as Dog 
# Send its name and breed as parameters to object and print . 
# Create 5 objects of dog class and print values .

print("========== QUESTION 1 ==========")
print()
class Dog:

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print("Name:", self.name)
        print("Breed:", self.breed)


# Creating 5 objects
dog1 = Dog("Tommy", "Labrador")
dog2 = Dog("Bruno", "German Shepherd")
dog3 = Dog("Rocky", "Pug")
dog4 = Dog("Max", "Beagle")
dog5 = Dog("Charlie", "Golden Retriever")

# Printing details
dog1.display()
print()

dog2.display()
print()

dog3.display()
print()

dog4.display()
print()

dog5.display()
print("\n\n")


# 2. Create a class Car . Initialize its attributes - name, brand, color, year 
#       Print all details and if year is less than 2000 print “ {car name } should go in scrap .

print("========== QUESTION 2 ==========")
print()
class Car:

    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def display(self):
        print("Car Name:", self.name)
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Year:", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap.")


# Creating objects
car1 = Car("Swift", "Maruti", "White", 2022)
car2 = Car("Civic", "Honda", "Black", 1998)
car3 = Car("i20", "Hyundai", "Red", 2021)

# Printing car details
car1.display()
print()

car2.display()
print()

car3.display()
