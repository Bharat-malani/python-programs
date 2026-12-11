st = input("Enter a string: ")
result = ""

for ch in st:
    if "A" <= ch <= "Z":
        result += chr(ord(ch) + 32)
    else:
        result += ch
        
print("Lower case : ", result)