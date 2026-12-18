# Compress a string by counting consecutive repeated characters.
# Hint: Example: aaabbc → a3b2c1

s = "aaabbc"
seen = {}
arr = []

for ch in s:
    seen[ch] = seen.get(ch, 0) + 1

for key, value in seen.items():
    arr.append(key)
    arr.append(str(value))

print("Consecutive repeated characters are : ", "".join(arr))

# Output : Consecutive repeated characters are :  a3b2c1
