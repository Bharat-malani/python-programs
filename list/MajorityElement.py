a = [2, 2, 1, 2, 3, 2, 2]
N = len(a)
seen = set()

for i in a:
    if i not in seen:
        seen.add(i)
        
        if a.count(i) > N / 2:
            print("Majority element is : ", i)
            break

else:
    print("No majority element fount! ")