


from cryptography.hazmat.primitives.asymmetric import dsa
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature



# Generate Private Key
private_key = dsa.generate_private_key(
    key_size=2048
)

# Generate Public Key
public_key = private_key.public_key()


# Input Message
message = input("Enter Message: ")

message_bytes = message.encode()


# Create Digital Signature
signature = private_key.sign(
    message_bytes,
    hashes.SHA256()
)

print("\nDigital Signature Created Successfully!")

print("Signature:", signature.hex())


# Verify Signature
try:

    public_key.verify(
        signature,
        message_bytes,
        hashes.SHA256()
    )

    print("\nSignature Verified Successfully!")
    print("Message is Authentic.")

except InvalidSignature:

    print("\nInvalid Signature!")
    print("Verification Failed!")
