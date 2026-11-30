#multiplication table
'''

print("Enter the number you want to be multiplied by 5:\n")
for x in range (1,11):
    print(5*x)
    '''
#Swapping of 2 numbers
'''
a = 10
b = 20
temp = a
a = b
b = temp    
print("a is :",a)
print("b is :", b)
'''

#To find greatest of 3 numbers:
#a = 10
#b = 20
#c = 5
'''
if (a>b and a>c):
    print("a is the greatest of all",)
elif (b>a and b>c):
    print("b is greatest of all",b)
else:
    print("c is greater", c)    
'''
    #second way
    # if(a>=b and a>=c)
    #     
'''    
print("Enter 3 values:")
a = int(input("Enter the first value"))
b =int(input("Enter the second value"))
c =int(input("Enter the third value"))   
if (a>b and a>c):
    print("a is the greatest of all",)
elif (b>a and b>c):
    print("b is greatest of all",b)
else:
 
    print("c is greater", c) 
'''    

#conversion of celsius to fahrenheit :conversion of temperature by using function argument
def celfahren():
 celcius_temp = int(input("Enter the temperature in celsius"))
 fahrenheit = celcius_temp* 9/5+32
 print("Fahrenheit value of temperature is: ", fahrenheit)
celfahren()

#Count of vowels
'''
text = "Hello! This is Shravani"
vowels = "aeiou"
cnt = 0
vowellist=[] # or list()
for char in text:
    if char in text.lower():
        if char in vowels:
         vowellist.append(char)
         cnt = cnt+1
print("Count of vowels is:", cnt)    
print("List of vowels is:", vowellist) 

name2 = input(" Enter your text")
vowels = "aeiou"
count = 0
mylist = []
for char in text.lower():
   if char in vowels:
      if char not in mylist:
       mylist.append(char)
       count = count = 1
print("The vowels are:\n",mylist)     
'''  

#print numbers if only number is divisible by 5
#num_list = [34,45,90,55,80,12]
#div_list = []
#for i in num_list:
 #  if (i % 5 == 0):
  #    div_list.append(i)
#print(div_list)

# only printing unique elements of the set
#num_list = (34,45,45)
#unique_list = list(set(num_list))
#print(unique_list)

# check whether it is a leap year divisible by 4 and 100
'''
year = int(input("Enter the year you want to check:"))
if ((year % 4 == 0) and (year % 100 != 0) or (year % 400 == 0)):
   print("It is a LEAP YEAR")
else :
   print("It is NOT A LEAP YEAR")   
   '''
'''
#printing pattern using 2 for loops i and j
for row in range(1,6):
   for num in range(row): #it will start from zero
      print(num + 1, end = " ")
   print("\n")     
#if we write row instead of num +1
for row in range(1,6):
   for num in range(row): #it will start from zero
      print(row, end = " ")  #it will print the same number
   print("\n")  
'''
'''
#PRINT THE NUMBER IN REVERSE
num=int(input("Enter the number"))
rev_num = 0
temp = num
while num > 0:
 digit = num % 10
 rev_num=rev_num*10 +digit 
 num=num//10
print("reverse number is:", rev_num)

if (rev_num == temp):
 print("IT IS A PALINDROM")
else:
 print("IT IS NOT A PALINDROM") 

#sum of 1st 10 numbers 
sum = 0
user = int(input("Enter the number upto which you wanna get sum"))
for i in range(0,user+1):
 sum=(sum+i)
print(sum) 
'''

'''
#findin the largest number
list =[45,54,98]
largest = list[0]
for num in list:
 if num > largest:
  largest = num
print("The largest number is:", largest)  

#findin the smallest number
list =[45,67,76]
smallest= list[0]
for num in list:
 if num < smallest:
  smallest = num
print("The smallest number is:", smallest)  


#total even and odd numbers in the list
list = [1,2,3,45,34,22]
even_number= 0
odd_number = 0
for i in list:
  if (i % 2==0):
   even_number=even_number+1

  else:
   odd_number= odd_number+1
print("Number of Even number is", even_number)
print("Number of Odd number is", odd_number)   


def add(num1,num2):
 sum =num1+num2
 print("sum is:", sum)
def sub(num1,num2):
 subtraction=num1-num2
 print("Subtraction is:", subtraction)
def mul(num1,num2):
 multiplication=num1*num2
 print("Multiplication is:",multiplication)
def div(num1,num2):
 division=num1/num2
 print("Division is:",division) 

add(11,13)
sub(21,31)
mul(24,26)
div(45,54) 
'''
'''
#taking input from users
def add():
 num1=int(input("Enter the first numbers"))
 num2=int(input("Enter the second number"))
 sum =num1+num2
 print("sum is:", sum)
def sub():
 num1=int(input("Enter the first numbers"))
 num2=int(input("Enter the second number"))
 subtraction=num1-num2
 print("Subtraction is:", subtraction)
def mul():
 num1=int(input("Enter the first numbers"))
 num2=int(input("Enter the second number"))
 multiplication=num1*num2
 print("Multiplication is:",multiplication)
def div():
 num1=int(input("Enter the first numbers"))
 num2=int(input("Enter the second number"))
 division=num1/num2
 print("Division is:",division) 

add()
sub()
mul()
div() 
'''
'''
#area of circle using function argument "radius"
import math

def area(radius):
 
 area = math.pi * radius**2
 print("Area of circle is :", area)
radius=4
area(radius)
 
def area(radius):
 
 area = math.pi * radius**2
 print("Area of circle is :", area)
radius = int(input("Enter the number you want to find radius of: "))
area(radius)

'''
#simple interest PRT/100
def interest(princi,time, rate=2):
 interest= princi*rate*time/100
 print("Interest of the given input is:", interest)

interest(10000,15) 