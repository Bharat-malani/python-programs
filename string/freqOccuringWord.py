s = "python is easy and python is powerful"
count = {}
max_count = 0
most_frequent = ""

for word in s.lower().split():
    count[word] = count.get(word,0) + 1
    
    if count[word] > max_count:
        max_count = count[word]
        most_frequent = word

print("Most frequent word : ", most_frequent)
print("Count of word : ", max_count)