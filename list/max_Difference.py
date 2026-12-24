a = [7, 1, 5, 3, 6, 4]
smallest = a[0]
max_diff = 0

for i in a:
    if i < smallest:
        smallest = i
    elif i - smallest > max_diff:
        max_diff = i - smallest
        
print("Max difference is : ", max_diff)