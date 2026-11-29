
# name = input("Enter your name:")
# v = "aeiouAEIOU"
# vc = 0
# for i in name:
#     if i in v:
#         vc+=1
# WordsCount = name.split(" ")
# rev = name[::-1]

# print("Welcome", name, "\nLength of your name is: ", len(name), "\nUpper Case: ", name.upper(), "\nLower case: ",name.lower(), "\nReverse:", rev, "\nVowels count : ", vc,"\nWords count : ",len(WordsCount) )

# if name == rev:
#     print("palindrom")
# else:
#     print("Not palindrom")
    
num = int(input("ENter any no: "))
sum = 1

for i in range(0,len(str(num))):
    sum *= int(str(num)[i])
    
for i in str(sum):
    sum *= int(i)
print(sum)