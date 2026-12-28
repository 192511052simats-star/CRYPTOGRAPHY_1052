
text = input("Enter plaintext: ").upper()
a = int(input("Enter a: "))
b = int(input("Enter b: "))

if a % 2 == 0 or a % 13 == 0:
    print("Invalid value of a")
else:
    result = ""

    for ch in text:
        if ch.isalpha():
            p = ord(ch) - 65
            c = (a * p + b) % 26
            result += chr(c + 65)
        else:
            result += ch

    print("Encrypted text:", result)
