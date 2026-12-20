li = [10,20,30,40,50]
evenIdx = []
oddIdx = []

for i in range(0, len(li)):
    if i % 2 == 0:
        evenIdx.append(li[i])
    else:
        oddIdx.append(li[i])
        
print("Even index elements are : ", evenIdx)
print("Odd index elements are : ", oddIdx)