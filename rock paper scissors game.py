import random

print("Rock Paper Scissors Game!")
print("1.Rock")
print("2.Paper")
print("3.Scissors")
try:
 user= int(input("Enter your choice (1-3): "))

 computer = random.randint(1,3)

 if user ==1:
    print("YOU CHOOSE ROCK")
 elif user ==2:
    print("YOU CHOOSE PAPER")
 elif user ==3:
    print("YOU CHOOSE SCISSORS")
 else:
    print("INVALID CHOICE")           

    if user>=1 and user<=3:
     if computer == 1:
        print("COMPUTER CHOOSE ROCK")  
     elif computer == 2:
        print("COMPUTER CHOOSE PAPER")
     else :
        print("COMPUTER CHOOSE SCISSORS")       
     if user==computer:
        print("IT'S A TIEEE")
     elif user == 1 and computer == 3:
        print("YOU WINNN")
     elif user== 2 and computer ==1:
        print("YOU WINNN")
     elif user == 3 and computer ==2:
        print("YOU WINNN")
     else:
        print("YOU LOSEEEE")           
except ValueError:
 print("Please enter numeric value")   
except NameError:
   print("Variable is not defined")             