li = [10,50,20,80,30,70]
first = second = li[0]

for num in li:
    if num > first:
        second = first
        first = num
    elif first > num > second:
        second = num
   
print("first Largest: ", first)
print("Second Largest : ", second)