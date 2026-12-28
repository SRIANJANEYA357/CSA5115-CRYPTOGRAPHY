PC1 = [
57,49,41,33,25,17,9,1,58,50,42,34,26,18,
10,2,59,51,43,35,27,19,11,3,60,52,44,36,
63,55,47,39,31,23,15,7,62,54,46,38,30,22,
14,6,61,53,45,37,29,21,13,5,28,20,12,4
]

PC2 = [
14,17,11,24,1,5,3,28,15,6,21,10,
23,19,12,4,26,8,16,7,27,20,13,2,
41,52,31,37,47,55,30,40,51,45,33,48,
44,49,39,56,34,53,46,42,50,36,29,32
]

shifts = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]


def permute(key, table):
    return ''.join(key[i-1] for i in table)


def generate_keys(key):
    key = bin(int(key, 16))[2:].zfill(64)

    key = permute(key, PC1)

    left = key[:28]
    right = key[28:]

    round_keys = []

    for i in range(16):
        left = left[shifts[i]:] + left[:shifts[i]]
        right = right[shifts[i]:] + right[:shifts[i]]

        combined = left + right
        round_key = permute(combined, PC2)

        round_keys.append(hex(int(round_key, 2))[2:].upper().zfill(12))

    return round_keys

key = input("Enter 64-bit key (Hex): ")

if len(key) == 16 and all(c in "0123456789ABCDEFabcdef" for c in key):
    round_keys = generate_keys(key)

    print("\nDES Round Keys:")

    for i, rk in enumerate(round_keys, 1):
        print("Round Key", i, ":", rk)

    print("\nTotal Round Keys Generated:", len(round_keys))
else:
    print("Invalid key! Enter exactly 16 hexadecimal characters.")
