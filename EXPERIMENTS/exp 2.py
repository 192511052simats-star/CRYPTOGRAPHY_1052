
text = input("Enter a string: ")

plain = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cipher = "QWERTYUIOPASDFGHJKLZXCVBNM"

result = ""

for ch in text.upper():
    if ch in plain:
        result += cipher[plain.index(ch)]
    else:
        result += ch

print("Encrypted text:", result)
