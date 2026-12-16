s = "Python is very easy"
word = s.split()

for i in range(len(word)):
    if i % 2 != 0:
        word[i] = word[i][::-1] 
        
print("Reverse even no string : ", " ".join(word))