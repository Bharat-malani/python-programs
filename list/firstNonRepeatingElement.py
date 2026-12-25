a = [2, 2, 1, 2, 3, 2, 2]
freq = {}

for num in a:
    freq[num] = freq.get(num, 0) + 1

for num in a:
    if freq[num] == 1:
        print("First non-repeating element : ", num)
        break
else:
    print("No non-repeating element")