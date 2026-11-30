'''
Docstring for list and dictionaries
student_list= [ "Sana", "Mina", "Victoria", "Jax"]
#print(student_list)
student_list[2] = "Sato"
print(student_list[2])

for student in student_list:
    print(student)
student_list.append("The8")    
print(student_list)
del student_list[1]
print(student_list)
'''

#employee list
#employee_list = ["Hideo", "Gakyeong", "Sinichi", "Yamaki"] 
#employee_list.remove("Yamaki")
#for employees in employee_list:
 #   print(employees)   

'''

dict_student = {
    "roll_no" : 43,
    "name" : "Cleo",
    "std" : 8,
    "marks" : 98
}
print(dict_student)

roll = dict_student["roll_no"]
print(roll)

roll_get = dict_student.get("roll_no")
print("by using get funtion roll no:", roll_get)

std = dict_student["std"]
print(std)


#adding new key value pair
dict_student["School"] = ["Holy Cross"]
print(dict_student)
#getting all keys
AllKeys= dict_student.keys()
print(AllKeys)
#getting all values
AllValues= dict_student.values()
print(AllValues)
#getting all keys in one line
for student_key in dict_student.keys():
 print(student_key)
#getting all values in one line
for student_value in dict_student.values():
 print(student_value) 

#changing marks from dictionary
 dict_student["marks"] = 100
 print(dict_student)
#duplicate key : it will not give any error but overwrites it
 dict_student = {
    "roll_no" : 43,
    "name" : "Cleo",
    "std" : 8,
    "marks" : 98,
    "marks" : 100
}
print(dict_student)

dict_employee = {
 "emp_id" : 143,
 "emp_name" : "Shanaya",
 "emp_dept" : "Marketing and Admin",
 "emp_salary" : 120000,
 "emp_exp" : 3
}
print(dict_employee)

#add new key value pair emp_JoinDt : 2025
dict_employee["emp_JoinDt"] = 2025
print(dict_employee)

#print employees department NameError
dept = dict_employee["emp_dept"]
print(dept)

#getting all keys
for employee_key in dict_employee.keys():
 print(employee_key)
#getting all values
for employee_value in dict_employee.values():
 print(employee_value) 
'''
'''
#create dictionaries of countries with its capitals
dict_country = {
 "India" : "New Delhi",
 "South Korea" : "Seoul",
 "Japan" : "Tokyo",
 "China" : "Beijing",
 "Indonesia" : "Jakarta"
} 


print(dict_country)
for country_key in dict_country.keys():
 print(country_key)

for country_value in dict_country.values():
 print(country_value) 
'''
#displaying capital of individual country

dict_country = {
 "India" : "New Delhi",
 "South Korea" : "Seoul",
 "Japan" : "Tokyo",
 "China" : "Beijing",
 "Indonesia" : "Jakarta"
} 

def getCapital(dict_country,capital):
 capital = dict_country.get(capital)
 print("capital=", capital)


getCapital(dict_country,"South Korea")

#displaying marks of students

dict_studmarks = {
 "Sam" : 98,
 "Tisha" : 92,
 "Lavender" : 95,
 "Jasmine": 97,
 "Sherlyn": 89
 }
def getMarks(dict_studmarks, marks):
 marks = dict_studmarks.get(marks)
 print("Marks=", marks)

getMarks(dict_studmarks,"Jasmine") 

# taking input from users

dict_studmarks = {
 "Sam" : 98,
 "Tisha" : 92,
 "Lavender" : 95,
 "Jasmine": 97,
 "Sherlyn": 89
 }
def getMarks(dict_studmarks, marks):
 stud_name = 
 marks = dict_studmarks.get(marks)
 print("Marks=", marks)

getMarks(dict_studmarks,"Jasmine") 