# right angle pattern
'''
# *
# * *
# * * *
# * * * *
# * * * * *

rows = 5
rows = int(input("Enter number of rows..."))
for r in range(1, rows + 1):
    for c in range(r): #for c in range(1, r + 1):
        print("*",end = " ")
    print()


# * * * * *
# * * * *
# * * *
# * *
# *

rows = int(input("Enter number of rows..."))
for r in range(rows , 0, -1):
    for c in range(r):
        print("*", end = " ")
    print()


rows = int(input("Enter number of rows..."))
for r in range(1, rows + 1):
    for c in range(1, rows - r + 2):
        print("*", end = " ")
    print()



#         *
#       * *
#     * * *
#   * * * *
# * * * * *
rows = int(input("Enter number of rows..."))
    #space logic
for r in range(1, rows + 1):
    for c in range(1, rows - r + 1):
        print(" ",end = " ")
    #stars logic
    for c in range(1,r + 1):
        print("*",end = " ")
    print()


#         *
#       * * *
#     * * * * *
#   * * * * * * *
# * * * * * * * * *
rows = 5
for r in range(1, rows + 1):
    #spaces
    for c in range(1, rows - r + 1):
        print(" ",end = " ")
        #stars
    for c in range(1, 2 * r):
        print("*",end = " ")
    print()


# * * * * * * * * *
#   * * * * * * *
#     * * * * *
#       * * *
#         *
rows = 5
for r in range(1, rows + 1):
    for c in range(1, r):
        print(" ",end = " ")
    for c in range(1, 2*(rows - r ) + 2):
        print("*",end = " ")
    print()


# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
rows = 5
for r in range(1, rows + 1):
    for c in range(1, r + 1):
        print(c, end = " ")
    print()

# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
rows = 5
for r in range(1,rows + 1):
    for c in range(1, r + 1):
        print(r,end = " ")
    print()


# 1 2 3 4 5
# 1 2 3 4
# 1 2 3
# 1 2
# 1
rows = 5
for r in range(1, rows + 1):
    for c in range(1, rows - r + 2):
        print(c,end = " ")
    print()

# 1
# 2 3
# 4 5 6
# 7 8 9 10
rows = 4
start = 1
for r in range(1, rows + 1):
    for c in range(1, r + 1):
        print(start,end = " ")
        start += 1
    print()
    

# 5
# 4
# 3
# 2
number = 2345
while number != 0:
    digit = number % 10
    print(digit)
    number = number // 10

    '''

# sum of digits
# 4583 = 20
num = 4583
sum = 0
while num != 0:
    digit = num % 10
    sum += digit 
    num = num // 10
print(sum)