#Conditional statements

age = int(input("Enter your age :"))
if (age < 0 or age > 100):
  print("invalid age :")
elif age >= 18:
 print("Person is eligible to vote :")
else:
   print("Person is not eligible to vote") 