s = "hello python"
freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)




# from collections import Counter

# s = "Hello python"
# freq = Counter(s)

# print("Freq count : ", dict(freq))