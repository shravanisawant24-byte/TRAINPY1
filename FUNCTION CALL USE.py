
balance = 8000

while True:
    print("\n----- BANK MENU -----")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")
    
    try:  
        choice = int(input("Enter your choice: "))

        if choice == 1:
           amount = int(input("Enter deposit amount: "))
           balance = balance + amount
           print("Amount deposited successfully")
           print("Available Balance:", balance)

        elif choice == 2:
           amount = int(input("Enter withdrawal amount: "))

           if amount <= balance:
            balance = balance - amount
            print("Withdrawal successful")
            print("Available Balance:", balance)
           else:
            print("Insufficient Balance")

        elif choice == 3:
         print("Your Balance is:", balance)

        elif choice == 4:
         print("Thank you for using our bank!")
         break

        else:
           print("Invalid Choice")
    except ValueError :
     print ("Please enter only numeric value.")  

def check_balance(balance):
    print("Current balance:", balance)

def deposit(balance, amount):
    if amount <= 0:
        print("Enter a positive amount.")
        return balance
    balance += amount
    print("Deposited. New balance:", balance)
    return balance


def withdraw(balance, amount):
    if amount <= 0:
        print("Enter a positive amount.")
        return balance
    if amount > balance:
        print("Insufficient balance.")
        return balance
    balance -= amount
    print("Withdrawn. New balance:", balance)
    return balance


def bank_app(balance=100000):
    while True:
        choice = input("\n1.Balance  2.Deposit  3.Withdraw  4.Exit: ")

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            amt = int(input("Deposit amount: "))
            balance = deposit(balance, amt)
        elif choice == "3":
            amt = int(input("Withdraw amount: "))
            balance = withdraw(balance, amt)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")
    


bank_app()        


