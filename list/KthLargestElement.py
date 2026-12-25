li = [64, 34, 25, 12, 22, 11, 90]
n = len(li)
k = int(input("Enter kth position to find : "))

for i in range(n):
    for j in range(0, n - i -1):
        if li[j] < li[j + 1]:
            li[j], li[j + 1] = li[j + 1], li[j]
    
print(li)
if 1 <= k <= n:
    print(f"{k}th largest element : ", li[k - 1])
else:
    print("Enter a valid range between 1 and ",n)
    