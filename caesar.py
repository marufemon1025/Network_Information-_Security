
text = input("Enter Plain Text: ")
key = int(input("Enter Key: "))

encrypted = ""

for char in text:

    if char.isupper():
        new_char = chr((ord(char) - 65 + key) % 26 + 65)
        encrypted += new_char

    elif char.islower():
        new_char = chr((ord(char) - 97 + key) % 26 + 97)
        encrypted += new_char

    else:
        encrypted += char

print("Encrypted Text:", encrypted)

decrypted = ""

for char in encrypted:

    if char.isupper():
        new_char = chr((ord(char) - 65 - key) % 26 + 65)
        decrypted += new_char

    elif char.islower():
        new_char = chr((ord(char) - 97 - key) % 26 + 97)
        decrypted += new_char

    else:
        decrypted += char

print("Decrypted Text:", decrypted)
