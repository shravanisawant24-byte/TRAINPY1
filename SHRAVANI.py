# print("Hello World")
# print("SHRAVANI HERE")
# criteria_age=21;
# age=int(input("enter your age"))
# if (age>criteria_age) :
#     print("ALLOWED TO VOTE")
# else :
#     print("NOT ALLOWED TO VOTE")

# min_bal = 2000
# current_bal = 8000
# withdraw_amt = int(input("ENTER WITHDRAWAL AMOUNT :"))

# if withdraw_amt <=0 : 
#     print("INVALID WITHDRAWAL AMOUNT")

# elif current_bal - withdraw_amt >= min_bal:
#     current_balance = current_bal - withdraw_amt
#     print("WITHDRAWAL SUCCESSFUL")
#     print("REMAINING BALANCE:", current_bal)     
 
# else :
#     print("INSUFFICIENT BALANCE. MINIMUM BALANCE OF 5000 MUST BE MAINTAINED")
#     print("CURRENT BALANCE:", current_bal)  

# a=int(input("Enter the first number:"))
# b=int(input("Enter the second number"))

# print("1.Addition \n")
# print("2.Subtraction\n")
# print("3.Division\n")
# print("4.Multiplication\n")
# choice = input("Enter which operation you wanna perform\n")
# if (choice=="1") :
#     print(a+b)
# elif (choice=="2"):
#     print(a-b)
# elif (choice=="3"):
#     if(b!=0):
#        print(a/b)
# # elif (choice=="4"):
# #     print(a *b)
# # else :
# #     print("INVALID INPUT ")    
#Banking application using if, else and elif        
min_bal = 5000
current_bal = 8000
print("1.DEPOSIT")
print("WITHDRAW")
print("SHOW BALANCE")
choice = int(input("Enter which operation you wanna perform\n"))
if (choice ==1) :
    amt_todeposit=int(input("HOW MUCH AMOUNT YOU WANNA DEPOSIT\n"))
    current_bal= current_bal + amt_todeposit
    print("CURRENT BALANCE IS:", current_bal)
elif (choice ==2) :
    amt_towithdraw=int(input("HOW MUCH AMOUNT YOU WANNA WITHDRAW\n"))    
    if amt_towithdraw <=0 : 
     print("INVALID WITHDRAWAL AMOUNT")
    

    elif current_bal - amt_towithdraw >= min_bal:
     current_bal = current_bal - amt_towithdraw
     print("WITHDRAWAL SUCCESSFUL")
     print("REMAINING BALANCE:", current_bal)
    else :
     print("INSUFFICIENT BALANCE. MINIMUM BALANCE OF 5000 MUST BE MAINTAINED")
     print("CURRENT BALANCE:", current_bal)  

elif (choice ==3):
     print("CURRENT BALANCE IS:", current_bal)
else :
   print("INVALID INPUT")