li = [10,20,15,30,40,50]

li.insert(0,5)
print("Adding element 5 at the beginning : ", li)

li.append(60)
print("Adding element 60 at the ending : ", li)

li = [x for x in li if x != 30]
print("Removing 30 : ", li)

li = [li[i] for i in range(0, len(li)) if i != 4]
print("Deleting element at specific index 4 : ", li)

# rev = []
# for i in range(len(li) - 1, -1, -1):
#     rev.append(li[i])

rev = [li[i] for i in range(len(li) - 1, -1, -1)]
print("Reverse list : ", rev)

for i in range(0, len(li)):
    for j in range(i + 1, len(li)):
        if li[i] > li[j]:
            temp = li[i]
            li[i] = li[j] 
            li[j] = temp
print("Ascending Sorted list is : ", li)

for i in range(0, len(li)):
    for j in range(i + 1, len(li)):
        if li[i] < li[j]:
            temp = li[j]
            li[j] = li[i]
            li[i] = temp
        
print("Descending sorted : ", li)

li2 = [70,80,90]
for i in li2:
    li.append(i)
print("After appending second list : ", li)