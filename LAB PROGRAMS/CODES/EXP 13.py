from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad, unpad

# Get input from the user
plaintext = input("Enter plaintext: ")

key = bytes.fromhex("0123456789ABCDEFFEDCBA9876543210")
iv = bytes.fromhex("1234567890ABCDEF")

# Encryption
cipher = DES3.new(key, DES3.MODE_CBC, iv)

padded_text = pad(plaintext.encode(), 8)
encrypted = cipher.encrypt(padded_text)

print("Encrypted text:", encrypted.hex().upper())

# Decryption
decipher = DES3.new(key, DES3.MODE_CBC, iv)

decrypted = unpad(decipher.decrypt(encrypted), 8)

print("Decrypted text:", decrypted.decode())
