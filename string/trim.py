name = "  india    my"
st = "india is my country"

print("After removing all spaces :", name.replace(" ",""))

print("Count of words : ", len(st.split(" ")))

largest = max(st.split(), key=len)
print("Largest : ", largest)