from Crypto.Util.Padding import pad, unpad

# Get plaintext from user
plaintext = input("Enter plaintext: ")

# Convert into bytes
data = plaintext.encode()

# Apply PKCS7 padding
padded_data = pad(data, 8)

print("Original Text:", plaintext)
print("Padded Data:", padded_data)
print("Padded Length:", len(padded_data))

# Remove padding
unpadded_data = unpad(padded_data, 8)

print("Unpadded Text:", unpadded_data.decode())
