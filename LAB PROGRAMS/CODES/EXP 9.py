
import random
import string

def encrypt(text, key):
    result = ""

    for p, k in zip(text, key):
        value = (ord(p) - 65 + ord(k) - 65) % 26
        result += chr(value + 65)

    return result


def decrypt(ciphertext, key):
    result = ""

    for c, k in zip(ciphertext, key):
        value = (ord(c) - 65 - (ord(k) - 65)) % 26
        result += chr(value + 65)

    return result


plaintext = input("Enter plaintext: ").upper().replace(" ", "")

key = ''.join(random.choice(string.ascii_uppercase)
              for _ in range(len(plaintext)))

ciphertext = encrypt(plaintext, key)
decrypted = decrypt(ciphertext, key)

print("\nPlaintext:", plaintext)
print("Generated Key:", key)
print("Ciphertext:", ciphertext)
print("Decrypted text:", decrypted)
