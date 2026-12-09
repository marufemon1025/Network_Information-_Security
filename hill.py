

import numpy as np
from sympy import Matrix



# Key Matrix
key = np.array([
    [3, 3],
    [2, 5]
])

# Input
text = input("Enter Plain Text: ").upper()
text = text.replace(" ", "")

# Add X if odd length
if len(text) % 2 != 0:
    text += "X"


# Encryption
encrypted = ""

for i in range(0, len(text), 2):

    p = np.array([
        ord(text[i]) - 65,
        ord(text[i + 1]) - 65
    ])

    c = np.dot(key, p) % 26

    encrypted += chr(int(c[0]) + 65)
    encrypted += chr(int(c[1]) + 65)

print("Encrypted Text:", encrypted)


# Decryption
inverse_key = Matrix(key).inv_mod(26)
inverse_key = np.array(inverse_key).astype(int)

decrypted = ""

for i in range(0, len(encrypted), 2):

    c = np.array([
        ord(encrypted[i]) - 65,
        ord(encrypted[i + 1]) - 65
    ])

    p = np.dot(inverse_key, c) % 26

    decrypted += chr(int(p[0]) + 65)
    decrypted += chr(int(p[1]) + 65)

print("Decrypted Text:", decrypted)
