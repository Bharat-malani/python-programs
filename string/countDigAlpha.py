s = "India123@#"
dg = 0
al = 0
sp = 0
for ch in s:
    print("ASCII value : ", ord(ch))
    if "0" <= ch <= "9":
        dg += 1
    elif "a" <= ch <= "z":
        al += 1
    else:
        sp +=1
        
print("Digits : ", dg)
print("Alphabets : ", al)
print("Special : ", sp)