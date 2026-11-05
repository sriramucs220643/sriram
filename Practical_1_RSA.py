p = 61
q = 53

n = p * q
phi = (p - 1) * (q - 1)
e = 17
d = pow(e, -1, phi)

message = 65
ciphertext = pow(message, e, n)
decrypted = pow(ciphertext, d, n)

print("Public key:", (e, n))
print("Private key:", (d, n))
print("Original message:", message)
print("Encrypted message:", ciphertext)
print("Decrypted message:", decrypted)
