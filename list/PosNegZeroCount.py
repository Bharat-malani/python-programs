li = [0,-4,-2,5,7,2,-1]
pos, neg, zero = 0, 0, 0

for i in li:
    if i > 0:
        pos += 1
    elif i < 0:
        neg += 1
    else:
        zero += 1
        
print(f"Total positive are : {pos} , negative are : {neg} , zero are : {zero}")