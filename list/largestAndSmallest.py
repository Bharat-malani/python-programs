li = [20,10,40,30,50,15,90,5]
smallest = li[0]
largest = li[0]

for i in li:
    if i < smallest:
        smallest = i
    elif i > largest:
        largest = i

print(f"Smallest is : {smallest} and largest is : {largest}")