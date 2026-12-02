print("-----------------MENU-----------------")
dict_cafe = {
    "Cappuchino" : 20,
    "Latte" : 50,
    "cake" : 20,
    "fries" : 100,
    "cheese  fries" : 140,
    "tandoori vadapav" : 90,
    "barbeque vadapav" : 110
    }

print(dict_cafe)
items = dict_cafe.keys()
prices = dict_cafe.values()
for prod, rate in dict_cafe.items():
  print("Product:", prod)
  print("Rate:", rate)
dict_cart ={}
while True:
 choice = input("What do you want to order?? (OR STOP) : ")
 if choice == "STOP":
   break
 if choice in dict_cafe:
   quantity = int(input("How many?"))

   rate = dict_cafe[choice]
   total = rate * quantity
   dict_cart[choice] = dict_cart.get(choice, 0) + total
   print("SUCCESS! ADDED TO CART")
else:
 print("Product not available!")

print("\n--------FINAL BILL--------")

for prod, price in dict_cart.items():
  print(prod," : ",rate)
print("Total Bill:", sum(dict_cart.values()))  


