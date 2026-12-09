



# Prime Numbers
p = 61
q = 53

# Calculate n
n = p * q

# Calculate Phi
phi = (p - 1) * (q - 1)

# Public Key
e = 17

# Private Key
d = pow(e, -1, phi)

print("Public Key:", (e, n))
print("Private Key:", (d, n))


# Input Message
message = input("\nEnter Plain Text: ")


# Encryption
encrypted = []

for char in message:

    value = ord(char)

    cipher = pow(value, e, n)

    encrypted.append(cipher)

print("\nEncrypted Text:", encrypted)


# Decryption
decrypted = ""

for value in encrypted:

    original = pow(value, d, n)

    decrypted += chr(original)

print("Decrypted Text:", decrypted)
