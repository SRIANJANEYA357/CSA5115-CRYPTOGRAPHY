
from collections import Counter

def decrypt(text, key):
    result = ""

    for ch in text:
        if ch.isalpha():
            value = (ord(ch.upper()) - 65 - key) % 26
            result += chr(value + 65)
        else:
            result += ch

    return result


ciphertext = input("Enter ciphertext: ").upper()

frequency = Counter(ch for ch in ciphertext if ch.isalpha())

if frequency:
    most_common = frequency.most_common(1)[0][0]

    # Assume the most frequent letter represents E
    key = (ord(most_common) - ord('E')) % 26

    plaintext = decrypt(ciphertext, key)

    print("\nCiphertext:", ciphertext)
    print("Most frequent character:", most_common)
    print("Estimated Key:", key)
    print("Decrypted text:", plaintext)
else:
    print("No alphabetic characters found.")
