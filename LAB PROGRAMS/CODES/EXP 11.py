
from collections import Counter

def frequency_attack(text):
    english_frequency = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

    frequency = Counter(ch for ch in text.upper() if ch.isalpha())

    cipher_frequency = [item[0] for item in frequency.most_common()]

    mapping = {}

    for i in range(len(cipher_frequency)):
        mapping[cipher_frequency[i]] = english_frequency[i]

    result = ""

    for ch in text.upper():
        if ch.isalpha():
            result += mapping.get(ch, '?')
        else:
            result += ch

    print("\nCharacter Frequencies:")
    for ch, count in frequency.most_common():
        print(ch, ":", count)

    return result


ciphertext = input("Enter ciphertext: ")

plaintext = frequency_attack(ciphertext)

print("\nCiphertext:", ciphertext)
print("Probable Plaintext:", plaintext)
