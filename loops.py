 
# for i in range(1,6):
#  print(i)


 #verify the password and allow user to login to the application. correct password is : cs is fun!!
#using while loop
# correct_password = "cs is fun"
# password = input("Enter your password..:")

# while correct_password != password:
#   num_of_iterations +=1
#   print("Incorrect password,please enter again...")
#   password = input("Enter your password...")

correct_password = "cs is fun"
password = input("Enter your password..:")
attempts = 5
isLoggedIn = False
for i in range(attempts):
  if password == correct_password:
    isLoggedIn = True
    break
  password = input("Renter your password..")
  if isLoggedIn:
   print("Login successful")