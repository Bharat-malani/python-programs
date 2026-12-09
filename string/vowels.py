str = "Python programming"
vowels = 0

for ch in str:
    if ch in "aeiouAEIOU":
        vowels +=1
    else:
        print("There is no vowels!")

print("Vowels : ", vowels)