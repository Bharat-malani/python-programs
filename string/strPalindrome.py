strs = input("Enter a string: ")
rev = "" 
for ch in range(len(strs) -1, -1, -1):
    rev += strs[ch]

if rev == strs:
    print("String is palindrome")
else:
    print("String is not palindrome")
    