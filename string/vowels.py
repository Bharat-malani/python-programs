str = "Python programming"
vowels = 0
consonent = 0

for ch in str:
    if ch in "aeiouAEIOU":
        vowels +=1
    else:
        consonent += 1

print("Vowels : ", vowels)
print("Consonents : ", consonent)