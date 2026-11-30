# class Person:
#     dept = "Aiml"
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def getAge(self):
#         return self.age    
# p1 = Person("Shravani", 20)   
# p_name = p1.name
# print("Name :", p_name)      

# p_age = p1.getAge() #get age by using function 
# print("Age:", p_age)

# p_dept = p1.dept
# print("Department:", p_dept)


# #create class name : circle
# #find area and circumference
# #using math pakage for taking value of pi instead of manual 3.14 
# import math
# class Circle:
#     def __init__(self,radius):
#         self.radius = radius
#     def calculate_area(self):    
#         area = math.pi * self.radius * self.radius      #using math.pi in place of 3.14
#         return area
#     def calculate_circumference(self):
#         circumference = 2 * math.pi * self.radius
#         return circumference 
    
# r = int(input("Enter the radius for which you want to calculate area of circle:"))
# c = Circle(r)

# print("AREA OF CIRCLE IS:", round(c.calculate_area(),2) )   

# print("CIRCUMFERENCE OF CIRCLE IS:", round(c.calculate_circumference(),2))


#create a class - Course_info
#collegeName - "Saraswati"(attribute)
#showInfo()
#print - My course is (course_name) of duration (number) at (college name)

class Course_info:
    college_name = "Saraswati"
    def __init__(self,course_name,duration):
        self.course_name = course_name
        self.duration = duration
    def show_info(self):
        print("College_name:", self.college_name)   
        print("Course_name:", self.course_name) 
        print("Duration is:", self.duration)

obj_1 = Course_info("AIML", "4 Years")    
obj_2 = Course_info("IT", "3 years")
obj_3 = Course_info("COMPS", "5 years")


obj_1.show_info()
obj_2.show_info()
obj_3.show_info()

