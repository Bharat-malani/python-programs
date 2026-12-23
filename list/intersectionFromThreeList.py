a = [1, 2, 3, 4, 5]
b = [2, 4, 6, 8]
c = [2, 4, 10]
# intersection = []

# for i in range(len(a)):
#     if a[i] in b and c:
#         intersection.append(a[i])

# print("Intersecting elements are : ",intersection)

intersection = list(set(a) & set(b) & set(c))
print("Intersecting elements are : ",intersection)