str = "programming"
a = []
for c in str:
    if c not in a:
        a.append(c)
    
print("Removing duplicate characters : ", "".join(a))