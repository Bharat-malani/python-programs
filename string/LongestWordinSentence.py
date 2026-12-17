s = "india is very beautiful"
longest = ""

for word in s.split():
    if len(word) > len(longest):
        longest = word
print("Longest word : ", longest)

# s = "india is very beautiful"
# arr = s.split()
# maxlargest = len(arr[0])
# longest = arr[0]

# for i in range(1,len(arr)):
#     if len(arr[i]) > longest:
#    maxlargestngest = len(maxlargest
#         longest = arr[i]

# print("Longest Word in the sentence is : ", longest)