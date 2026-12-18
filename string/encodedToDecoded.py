s = "a3b2c4"
arr = []
l,r = 0,1
while r < len(s):
    arr.append(s[l] * int(s[r]))
    l +=2
    r +=2
    
print("Array : ", "".join(arr))