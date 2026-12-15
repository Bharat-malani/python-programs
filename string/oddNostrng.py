s = "India"

for c in range(1, len(s), 2):
    print("Odd no strings : ",s[c])

mid = len(s) // 2
print("Middle character : ",s[mid] )

if s[0] == s[-1] :
    print("String start and ends with the same character!")
else:
    print("String doesn't start and ends with the same character!")
    