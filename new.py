# class BankAccount:
#     def __init__(self, account_number,balance):
#         self.account_number = account_number
#         self.__balance= balance

#     def deposit(self,amount):
#         self.__balance+= amount

#     def get_balance(self):
#         return self.__balance
# account = BankAccount("345678911", 8000)      
# account.deposit(1000)
# print(account.get_balance())

#define a class calc add sub mul div creste its object with two number and call each and every object for its two number
class Calculator:
 def __init__(self,num1,num2):
    self.num1= num1
    self.num2= num2

 def add(self):
   Sum=self.num1 + self.num2
   print("Addition:", Sum )

 def subtract(self):
   Sub=self.num1-self.num2
   print("Subtraction:", Sub)

 def multiply(self):
    Mul=self.num1*self.num2
    print("Multiplication is:", Mul)

 def divide(self):
   Divi=self.num1/self.num2
   print("Division is:", Divi)

obj1 = Calculator(45,45)
obj2 = Calculator(29,17)
obj3 = Calculator(36,38)
obj4 = Calculator(20,30)

obj1.add()
obj2.subtract()
obj3.multiply()
obj4.divide()



