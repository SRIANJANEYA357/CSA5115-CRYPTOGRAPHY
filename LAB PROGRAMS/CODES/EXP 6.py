
def create_key(keyword):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    key = ""

    for ch in keyword.upper() + alphabet:
        if ch.isalpha() and ch not in key:
            key += ch

    return key


def encrypt(text, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for ch in text:
        if ch.isalpha():
            index = alphabet.index(ch.upper())
            result += key[index]
        else:
            result += ch

    return result


def decrypt(text, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for ch in text:
        if ch.isalpha():
            index = key.index(ch.upper())
            result += alphabet[index]
        else:
            result += ch

    return result


keyword = input("Enter keyword: ")
plaintext = input("Enter plaintext: ")

key = create_key(keyword)
ciphertext = encrypt(plaintext, key)
decrypted = decrypt(ciphertext, key)

print("\nSubstitution Alphabet:", key)
print("Plaintext:", plaintext)
print("Ciphertext:", ciphertext)
print("Decrypted text:", decrypted)
