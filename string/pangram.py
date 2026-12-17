word1 = "listen"
word2 = "silent"
Anagram = False

for ch in word2:
    if word1.__contains__(ch):
        Anagram = True
    else:
        Anagram = False

if Anagram is True:
    print("Anagram")
else:
    print("Not anagram")