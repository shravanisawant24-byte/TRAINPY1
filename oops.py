class Person:
    dept = "Aiml"
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def getAge(self):
        return self.age    
p1 = Person("Shravani", 20)   
p_name = p1.name
print("Name :", p_name)      

p_age = p1.getAge() #get age by using function 
print("Age:", p_age)

p_dept = p1.dept
print("Department:", p_dept)