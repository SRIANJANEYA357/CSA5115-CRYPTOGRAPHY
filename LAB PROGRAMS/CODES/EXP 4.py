
import math

def encrypt(text, a, b):
    result = ""

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            x = ord(ch) - base
            result += chr(((a * x + b) % 26) + base)
        else:
            result += ch

    return result


def decrypt(text, a, b):
    result = ""
    a_inv = pow(a, -1, 26)

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            y = ord(ch) - base
            result += chr((a_inv * (y - b) % 26) + base)
        else:
            result += ch

    return result


plaintext = input("Enter plaintext: ")
a = int(input("Enter key a: "))
b = int(input("Enter key b: "))

if math.gcd(a, 26) == 1:
    ciphertext = encrypt(plaintext, a, b)
    decrypted = decrypt(ciphertext, a, b)

    print("\nPlaintext:", plaintext)
    print("Ciphertext:", ciphertext)
    print("Decrypted text:", decrypted)
else:
    print("Invalid key! Key a must be coprime with 26.")
