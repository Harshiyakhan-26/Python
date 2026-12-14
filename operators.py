# operators

num1 = input("enter num1: ")
num2 = input("enter num2: ")

num1 = int(num1) #type casting
num2 = int(num2)
#arithematic operations

add = num1 + num2
sub = num1 - num2
mul = num1 * num2
div = num1 / num2
rem = num1 % num2

print("Arithematic operators ..........................")
print(add)
print(sub)
print(mul)
print(div)
print(rem)

#assignment operators
print("Assignment operators...............................")
print( 10 == 10)
print( "== ope : {num1 == num2}")

# comparission operators
print("Camparission operators...............................")
print(f"> ope : {num1 > num2}")
print(f"< ope : {num1 < num2}")
print(f">= ope : {num1 >= num2}")
print(f"<= ope : {num1 <= num2}")

# logical operators
print("Logical operators....................................")
print("AND operator..........")
print(f"True and True : {True and True}")
print(f"True and False : {True and False}")
print(f"False and True : {False and True}")
print(f"False and False : {False and False}")

print("OR operators...........")
print(f"True or True : {True or True}")
print(f"True or False : {True or False}")
print(f"False or True : {False or True}")
print(f"False or False : {False or False}")

print("Not operator.....")
print(f"Not true : {not True}")
print(f"Not False : { not False }")

print("Bitwise operators.............")
print (20 >> 10)
print (20 << 10)
