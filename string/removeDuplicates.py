s = "hello python"
seen = set()
char = []

for ch in s:
    if ch not in seen:
        seen.add(ch)
        char.append(ch)
        
print("After removing Duplicates : ", "".join(char))
