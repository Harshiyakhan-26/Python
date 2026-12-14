#Nested if

age = int(input("Enter your age: "))
is_bot = True
if(not is_bot):
    if (age < 0 or age > 100):
        print("invalid age ... ")
    elif (age >= 18):
        print("eligible to vote ... ")
    else:
        print("not eligible to vote ... ")
else:
    print("Bots are not allowed to vote ..... ")