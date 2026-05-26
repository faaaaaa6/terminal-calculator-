import auth

while True:
  print("\n---LOGIN SYSTEM---")

  print("1. Register")
  print("2.Login")
  print("3.Exit")

  try:

    choice = int(input("Enter your choice: "))

    if choice == 1:
       auth.register()

    elif choice == 2:
       auth.login()   

    elif choice == 3:
      print("program ended")
      break  

    else:

      print("Invalid choice")

  except ValueError:

    print("pkease enter numbers only")    

    
