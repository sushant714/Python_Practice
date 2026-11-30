#1. ATM PIN Retry System
pin = 1
while pin<=3:
  a = int(input("Enter Your PIN: "))
  if a == 4321:
    print("Access Granted!")
    break
  else:
    print("Wrong PIN!")
    pin += 1
else:
  print("Card Blocked!")

#2. Shopping Cart Total
n = int(input("Enter Number of Items: "))
total = 0
for i in range(n):
  i += 1
  price = float(input(f"{i}.Enter Item Price:₹"))
  total = total + price
print(f"Your Total Bill:₹{total}")

#3. Even Order IDs Filter
for i in range(1,21):
  if i%2!=0:
    continue
  print(i)

#4. Retry Password Until Strong
i =1
while i>=0:
  password = input("Enter 8 digit password: ")
  if len(password)>=8:
    print("Password Saved!")
    break
  else:
    print("Try Again")

#5. Daily Revenue Tracker
total = 0
for i in range(1,8):
  income = int(input(f"{i}.Enter Your income:₹"))
  total = total + income
average = total/7
print(f"Total Weekly Income:₹{total}")
print(f"Average Daily Income:₹{average}")

  
  
    
  


  
  
    
  
  
  