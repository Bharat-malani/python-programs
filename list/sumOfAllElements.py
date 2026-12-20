l = [10,20,30,40]
sum = 0
for i in l:
    sum += i

avg = sum // len(l)

print("Sum of all elements are: ", sum)
print("First element is : ", l[0])
print("Last element is : ", l[-1])
print("Average is : ", avg)