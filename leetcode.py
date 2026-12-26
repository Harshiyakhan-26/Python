s = ['h', 'e', 'l', 'l', 'o']
reversed_list = []
length = len(s)
for i in range(length - 1, -1, -1):
    reversed_list = reversed_list +  [s[i]]
print(reversed_list)





left = 0
right = len(s)  - 1
while left < right:
    temp = s[left]
    s[left] = s[right]
    s[right] = temp