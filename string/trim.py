name = "  india    my"
st = "india is my country"

print("After removing all spaces :", name.replace(" ",""))

print("Count of words : ", len(st.split(" ")))

largest = max(st.split(), key=len)
print("Largest : ", largest)



charDig = "1234323"
digit = False

for ch in charDig:
    if '0' <= ch <= '9':
        digit = True
    else:
        digit = False
        
        
if digit is True:
    print("String contains only digits")
else:
    print("String not contains only digits")
    