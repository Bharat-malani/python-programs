s = "hello python"
freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)


# Printing first non repeating character
first = []
for ch, count in freq.items():
    if count == 1:
        first.append(ch)
print("First non repeating character : ", first[0])



# Counting duplicates
duplicates = [ch for ch, count in freq.items() if count > 1]
print(duplicates)
'''
OR
seen = set()
duplicate = []

for ch in s:
    if ch in seen and ch not in duplicate:
        duplicate.append(ch)
    seen.add(ch)

print("Duplicates : ",duplicate)
'''

# from collections import Counter

# s = "Hello python"
# freq = Counter(s)

# print("Freq count : ", dict(freq))