# li = [1,2,3,4,5]
# k = 2 % len(li)
# rotated = li[-k:] + li[:-k]
# print("Rotated List : ", rotated)

li = [1,2,3,4,5]
k = 2 % len(li)
li[:]= li[-k:] + li[:-k]
print("Rotated List : ", li)