li1 = [10,20,30,40,50]
li2 = [40,50,60,70,80]
notinSec = []

for i in li1:
    if i not in li2:
        notinSec.append(i)

print("Not in second list : ", notinSec)