n = 5
is_prime = True
for i in range(2, int(5 ** 0.5) + 1): #(5**0.5)is sqrt(5)
#for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break
if(is_prime):
    print("Prime")
else:
    print("not a prime")


