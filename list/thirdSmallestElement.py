li = [10,50,20,80,30,70]
first = second = third= float('inf')
for num in li:
    if num < first:
        third = second
        second = first
        first = num
    elif first < num < second:
        third = second
        second = num
    elif second < num < third:
        third = num
        
print("Third smallest : ", third)
print("Second smallest : ", second)
print("First smallest : ", first)