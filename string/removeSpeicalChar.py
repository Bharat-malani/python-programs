s = "india@gmail!%123$"
arr = []
sp = "!@#$%^&*()"
for i in range(len(s)):
    if s[i] not in sp:
        arr.append(s[i])
        
print("After removing special characters : ", "".join(arr))