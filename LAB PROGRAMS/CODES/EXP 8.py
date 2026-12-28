
import numpy as np

key = np.array([[3, 3], [2, 5]])

def encrypt(text):
    text = text.upper().replace(" ", "")

    if len(text) % 2 != 0:
        text += 'X'

    result = ""

    for i in range(0, len(text), 2):
        a = ord(text[i]) - 65
        b = ord(text[i+1]) - 65

        values = np.dot(key, [a, b]) % 26

        result += chr(values[0] + 65)
        result += chr(values[1] + 65)

    return result


def decrypt(text):
    inverse = np.linalg.inv(key)
    inverse = np.round(inverse * 26).astype(int) % 26

    result = ""

    for i in range(0, len(text), 2):
        a = ord(text[i]) - 65
        b = ord(text[i+1]) - 65

        values = np.dot(inverse, [a, b]) % 26

        result += chr(values[0] + 65)
        result += chr(values[1] + 65)

    return result


plaintext = input("Enter plaintext: ")

ciphertext = encrypt(plaintext)
decrypted = decrypt(ciphertext)

print("\nPlaintext:", plaintext.upper())
print("Ciphertext:", ciphertext)
print("Decrypted text:", decrypted)
