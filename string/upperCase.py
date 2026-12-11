st = input("Enter a string: ")
result = ""
for ch in st:
    if 'a' <= ch <='z':
        result += chr(ord(ch) - 32)
    else:
        result.append(ch)
        
print("Result : ", result)