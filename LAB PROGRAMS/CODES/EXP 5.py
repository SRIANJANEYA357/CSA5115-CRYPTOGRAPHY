
def decrypt(ciphertext, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for ch in ciphertext:
        if ch.isalpha():
            index = key.index(ch.upper())
            result += alphabet[index]
        else:
            result += ch

    return result


ciphertext = input("Enter ciphertext: ")
key = input("Enter substitution key: ").upper()

if len(key) == 26 and len(set(key)) == 26 and key.isalpha():
    plaintext = decrypt(ciphertext, key)

    print("\nCiphertext:", ciphertext)
    print("Substitution Key:", key)
    print("Decrypted text:", plaintext)
else:
    print("Invalid substitution key!")
