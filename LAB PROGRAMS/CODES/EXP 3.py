
def encrypt(text, key):
    result = ""
    key = key.upper()
    j = 0

    for ch in text:
        if ch.isalpha():
            shift = ord(key[j % len(key)]) - ord('A')
            base = ord('A') if ch.isupper() else ord('a')

            result += chr((ord(ch) - base + shift) % 26 + base)
            j += 1
        else:
            result += ch

    return result


def decrypt(text, key):
    result = ""
    key = key.upper()
    j = 0

    for ch in text:
        if ch.isalpha():
            shift = ord(key[j % len(key)]) - ord('A')
            base = ord('A') if ch.isupper() else ord('a')

            result += chr((ord(ch) - base - shift) % 26 + base)
            j += 1
        else:
            result += ch

    return result


plaintext = input("Enter plaintext: ")
key = input("Enter key: ")

ciphertext = encrypt(plaintext, key)
decrypted = decrypt(ciphertext, key)

print("\nPlaintext:", plaintext)
print("Key:", key)
print("Ciphertext:", ciphertext)
print("Decrypted text:", decrypted)
