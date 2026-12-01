# #Single Inheritence
# import math

# class shape:
#     def cal_area():
#         pass
#     def cal_peri():
#         pass
# class Circle(shape): 
#     def __init__(self,r):
#         self.r =r

#     def calc_area(self):
#         return math.pi * self.r * self.r
    
#     def calc_peri(self):
#         return 2*math.pi*self.r
    
# r = int(input("Enter the radius:"))
# c1 = Circle(r)
# c_area = round(c1.calc_area(),2)
# c_peri = round(c1.calc_peri(),2)
# print("AREA OF CIRCLE :", c_area)
# print("PERIMETER OF CIRCLE:", c_peri)    

# class Rectangle(shape):
#     def __init__(self,l,b):
#        self.l = l 
#        self.b = b
#     def cal_area(self):
#         return self.l *self.b
#     def cal_peri(self):
#         return 2*self.l*self.b
    
# l =(int(input("Enter th Length")))
# b = (int(input("Enter the breadth")))

# r1 = Rectangle(l,b)
# r_area = round(r1.cal_area(),2)    
# r_peri = round(r1.cal_peri(),2)

# print("AREA IF RECTANGLE:", r_area)
# print("PERIMETER OF RECTANGLE:", r_peri)
            
#Animal - parent class
#Dog - getName()
#     - getNoOfLegs()

class Animal:
    def __init__(self,name):
        self.name = name

    def getName(self):
        print("Animal Name is:", self.name)

class Dog(Animal):
    def __init__(self,name,legs):
        #used to get value from parent class or else we use pass in parent class
        super(). __init__(name)
        self.legs = legs 
    def getNoOfLegs(self):
        print("Number of Legs:", self.legs)
d1 = Dog("LAVA", 4)
d1.getName()
d1.getNoOfLegs()


#Use of Super Keyword
class Company:
    def get_company_name(self):
        print("In parent class company")
        return "Samsung"

class Employee(Company):
    def info(self):
        c_name = super().get_company_name()
        print("Shanaya works at", c_name)

emp = Employee()
emp.info()
emp.get_company_name()
                
                #Multilevel Inheritence
class Vehicle:
 def Vehicle_info(self):
     print("Vehicle class is inside")
class Car(Vehicle):
 def car_info(self):
     print("Car class is inside")

class sports_car(Car):
    def sports_car_info(self):
        print("Sports car info is inside")

c1 =sports_car()
c1.car_info()
c1.sports_car_info()

class mother:
    def Mother_info(self):
        print("Mother class is inside")
class father(mother):
    def Father_info(self):
        print("Father class is inside")

class child(father):
    def Child_info(self):
        print("Child class is inside")

c3 =child()
c3.Mother_info()
c3.Father_info()                 
     
         #Multiple Inheritence

class Person:
    def person_info(self,name,age):
        print("Inside Person class")
        print('Name:',name, 'Age:',age)
class Company:
    def company_info(self,company_name,location):
        print("Inside Company Class")
        print('Company Name is:', company_name, 'Location is:', location )       

class Employee(Person, Company):
    def employee_info(self, salary, skill):
        print("Inside Employee Class")
        print('Salary is:', salary,'Skill is:', skill)
emp1 = Employee()
emp1.company_info('Samsung', 'South Korea' )
emp1.employee_info('Shravani', 20)

class Vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")
class Car(Vehicle):
    def car_info(self):
        print("Inside Car class")

class Truck(Vehicle):
    def truck_info(self):
        print("Inside Truck class") 

class Sports_Car(Car,Vehicle):
    def sports_car_info(self):
        print("Inside Sports Car class")

s_car = Sports_Car()
s_car.car_info()
s_car.vehicle_info()
                             

#done inheritence
