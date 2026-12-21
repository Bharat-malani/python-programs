li = [10,50,20,80,30,70]
first = second = float('inf')
for num in li:
    if num < first:
        second = first
        first = num
    elif first < num < second:
        second = num
        
print("First smallest : ", first)
print("Second smallest : ", second)