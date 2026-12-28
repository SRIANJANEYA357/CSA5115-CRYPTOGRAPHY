
def encrypt(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + key) % 26 + base)
        else:
            result += ch
    return result


def decrypt(text, key):
    return encrypt(text, -key)


plaintext = input("Enter plaintext: ")
key = int(input("Enter key: "))

ciphertext = encrypt(plaintext, key)
decrypted = decrypt(ciphertext, key)

print("\nPlaintext:", plaintext)
print("Key:", key)
print("Ciphertext:", ciphertext)
print("Decrypted text:", decrypted)
