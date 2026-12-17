s = "The quick brown fox jumps over the lazy dog"

letter = {char for char in s.lower() if char.isalpha()}

if len(letter) == 26:
    print("Pangram")
else:
    print("Not Pangram")