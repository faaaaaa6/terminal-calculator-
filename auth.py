def register():

  username = input("Enter Username: ")
  password = input("Enter Password: ")

  file = open("user.txt","a")
  file.write(username + "," +  password + "\n")
  file.close()

  print( "Registration Successful🟢")

def login():

  username = input("Enter Username")
  password = input("Enter pasword")

  file = open("user.text","r")
  users = file.roadlines()
  file.close()

  for user in users:
    stored_username, stored_password = user.strip().split(",")

    if username == stored_username and password ==stored_password:
      print("Login Successful🟢")

      return
print("INVALID USERNAME OR PASSWORD")    
  

