s = "python is easy and python is powerful"
seen = set()
result = []
occur = []

for w in s.split():
    if w not in seen:
        seen.add(w)
        result.append(w)
    else:
        occur.append(w)
    
print("After removing duplicates : ", " ".join(result))
print("Word that occurs twice are : ", " ".join(occur))