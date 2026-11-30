try:
 num = int(input("Enter any number"))
 result = 100 / num    #if "result" variable is not defined in the code it will give a NameError
 print("result :", result)
except ZeroDivisionError:
 print("Don't enter zero. It will give an error.")
except ValueError:
 print("Don't enter character.")
except NameError:
 print("Variable is not defined") 
finally:
 print("in finally block") 