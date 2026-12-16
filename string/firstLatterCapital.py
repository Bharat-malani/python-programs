s = "india is my country"
w = s.split()

for i in range(len(w)):
    w[i] = chr(ord(w[i][0])- 32) + w[i][1:]
        
print("Letter capital : ", " ".join(w) )