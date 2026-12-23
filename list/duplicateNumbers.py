li = [1, 2, 3, 2, 4, 5, 3]
seen = set()
dup = []

for i in li:
    if i not in seen:
        seen.add(i)
    else:
        dup.append(i)

print("Duplicate numbers are : ", dup)