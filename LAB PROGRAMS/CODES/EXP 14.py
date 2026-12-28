from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

key = b"0123456789ABCDEF"
iv = b"1234567890123456"

plaintext = input("Enter plaintext: ").encode()

# Padding
padded_text = pad(plaintext, 16)

# ECB Encryption
ecb = AES.new(key, AES.MODE_ECB)
ecb_encrypted = ecb.encrypt(padded_text)

# CBC Encryption
cbc = AES.new(key, AES.MODE_CBC, iv)
cbc_encrypted = cbc.encrypt(padded_text)

print("\nECB Ciphertext:", ecb_encrypted.hex().upper())
print("CBC Ciphertext:", cbc_encrypted.hex().upper())

# ECB Decryption
ecb_dec = AES.new(key, AES.MODE_ECB)
ecb_decrypted = unpad(ecb_dec.decrypt(ecb_encrypted), 16)

# CBC Decryption
cbc_dec = AES.new(key, AES.MODE_CBC, iv)
cbc_decrypted = unpad(cbc_dec.decrypt(cbc_encrypted), 16)

print("\nECB Decrypted:", ecb_decrypted.decode())
print("CBC Decrypted:", cbc_decrypted.decode())

# Demonstrate error propagation
modified = bytearray(cbc_encrypted)
modified[0] = modified[0] ^ 1

cbc_test = AES.new(key, AES.MODE_CBC, iv)
error_result = cbc_test.decrypt(bytes(modified))

print("\nCBC Decryption after changing one ciphertext bit:",
      error_result.hex().upper())
