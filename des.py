


from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad



# Secret Key (8 Bytes)
key = b'12345678'


# Input
text = input("Enter Plain Text: ")

# Convert into Bytes
message = text.encode()


# Encryption
cipher = DES.new(key, DES.MODE_ECB)

padded_message = pad(message, DES.block_size)

encrypted = cipher.encrypt(padded_message)

print("\nEncrypted Text:", encrypted.hex())


# Decryption
cipher2 = DES.new(key, DES.MODE_ECB)

decrypted = cipher2.decrypt(encrypted)

original = unpad(decrypted, DES.block_size)

print("Decrypted Text:", original.decode())
