a = [2, 2, 1, 2, 3, 2, 2]
freq = {}

for num in a:
    freq[num] = freq.get(num, 0) + 1

print(freq)