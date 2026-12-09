


# Create 5x5 Matrix
def create_matrix(key):

    key = key.upper().replace("J", "I")

    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    result = ""

    for char in key + alphabet:

        if char in alphabet and char not in result:
            result += char

    matrix = []

    for i in range(0, 25, 5):
        matrix.append(list(result[i:i+5]))

    return matrix


# Find Position
def find_position(matrix, char):

    for row in range(5):
        for col in range(5):

            if matrix[row][col] == char:
                return row, col


# Prepare Text
def prepare_text(text):

    text = text.upper().replace("J", "I")
    text = "".join(c for c in text if c.isalpha())

    pairs = []
    i = 0

    while i < len(text):

        a = text[i]

        if i + 1 >= len(text):
            b = "X"
            i += 1

        elif text[i] == text[i+1]:
            b = "X"
            i += 1

        else:
            b = text[i+1]
            i += 2

        pairs.append((a, b))

    return pairs


# Encryption / Decryption
def playfair(text, matrix, mode):

    if mode == "encrypt":
        pairs = prepare_text(text)

    else:
        text = text.upper().replace("J", "I")

        if len(text) % 2 != 0:
            raise ValueError("Invalid ciphertext length")

        pairs = [
            (text[i], text[i+1])
            for i in range(0, len(text), 2)
        ]

    result = ""

    shift = 1 if mode == "encrypt" else -1

    for a, b in pairs:

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        # Same Row
        if r1 == r2:

            result += matrix[r1][(c1 + shift) % 5]
            result += matrix[r2][(c2 + shift) % 5]

        # Same Column
        elif c1 == c2:

            result += matrix[(r1 + shift) % 5][c1]
            result += matrix[(r2 + shift) % 5][c2]

        # Rectangle Rule
        else:

            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


# Main Program

key = input("Enter Keyword: ")
text = input("Enter Plain Text: ")

matrix = create_matrix(key)

print("\n5x5 Key Matrix:")

for row in matrix:
    print(row)

# Encryption
encrypted = playfair(text, matrix, "encrypt")

print("\nEncrypted Text:", encrypted)

# Decryption
decrypted = playfair(encrypted, matrix, "decrypt")

print("Decrypted Text:", decrypted)

print("Remove padding X manually if needed.")
