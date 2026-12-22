li = [0, 1, 0, 3, 12]
i = 0

for j in range(len(li)):
    if li[j] != 0:
        li[i], li[j] = li[j], li[i]
        i += 1

print("List : ", li)