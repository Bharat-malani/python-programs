ip = [1,2,2,3,4,4,5,5]
op = []

for i in ip:
    if i not in op:
        op.append(i)
        
print("Removing duplicates from the list : ", op)