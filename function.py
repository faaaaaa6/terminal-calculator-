def add(num1,num2):
  return num1+num2

def subtract(num1,num2):
  return num1-num2

def multiply(num1,num2):
  return num1*num2

def divide(num1,num2):
  return num1/num2

while True:
   print("\n --SMART CALCULATOR--")

   print("1.ADDITION")
   print("2.SUBTRACTION")
   print("3.MULTIPLICATION")
   print("4.DIVION")
   print("5.EXIT")

   choice =int(input("Enter your choice :"))

   if choice == 5:
     print("calculator closed")

     break
   
   num1 = int(input("Enter your first number"))
   num2 = int(input("Enter your second number"))

   if choice ==1:
     result=add(num1,num2)
     print("result= ", result)

   elif choice ==2:
     result = subtract(num1,num2)
     print("result= ",result)

   elif choice == 3:
     result = multiply(num1,num2)
     print("result= ",result) 

   elif  choice ==4:
     result = divide(num1,num2)
     print("result=",result)

   else:
     print("INVALID CHOICE")

        


      




     










      




  




  