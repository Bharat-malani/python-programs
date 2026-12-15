s = "India is My Country"
uc = 0
lc = 0

for ch in s:
    if "A" <= ch <= "Z":
        uc += 1
    elif "a" <= ch <= "z":
        lc += 1
    
        
print("Upper case : ", uc)
print("Lower case : ", lc)