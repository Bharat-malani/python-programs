li1 = [10,20,30,40,50]
li2 = [40,50,60,70,80]
common = []

for i in li1:
    if i in li2:
        common.append(i)
        
print("Common elements between two lists are : ", common)