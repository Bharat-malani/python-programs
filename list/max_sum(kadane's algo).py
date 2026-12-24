a = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
current_sum = a[0]
max_sum = a[0]

for num in a[1:]:
    current_sum = max(num, current_sum + num)
    max_sum = max(max_sum, current_sum)
    
print("Max sum is : ", max_sum)