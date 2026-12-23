# li = [1,2,3,5,6]
# actualSum = sum(li)
# expectedSum = 0

# for i in range(1, len(li) + 2):
#     expectedSum += i 
    
# print("Expected Sum = ", expectedSum)
# print("Actual Sum = ", actualSum)
# print("Missing number = ", expectedSum - actualSum)

li = [1,2,3,5,6]
n = len(li) + 1

actualSum = sum(li)
expectedSum = n * (n + 1) // 2

print("Missing number = ", expectedSum - actualSum)