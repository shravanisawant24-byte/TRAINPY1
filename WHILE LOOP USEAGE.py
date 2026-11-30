balance=8000
print("""
1.Deposit
2.Withdraw
3.Check Balance
4.Exit
""")
try:
 op=int(input("Enter the operation you want to perform: "))
 while True:
    if op==1:
        deposit=int(input("Enter the amount to deposit: "))
        balance=balance+deposit
        print("Transaction Successful")
        print("Your Current Balance is: ",balance)
        op=int(input("Enter the operation you want to perform: "))
    elif op==2:
        withdraw=int(input("Enter the amount to withdraw: "))
        balance=balance-withdraw
        print("Transaction Successful")
        print("Your Current Balance is: ",balance)
        op=int(input("Enter the operation you want to perform: "))
    elif op==3:
        print("Your Current Balance is: ",balance)
        op=int(input("Enter the operation you want to perform: "))
    elif op==4:
        break   
    else:
        print("Invalid Operation")
except:
    print("Please enter only numeric value.")        