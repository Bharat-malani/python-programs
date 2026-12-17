words = ["flower", "flow", "flight"]

if not words:
    prefix = ""
else:
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

print("Prefix : ", prefix)