from cryptography.hazmat.primitives.asymmetric import dsa
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

private_key = dsa.generate_private_key(key_size=2048)
public_key = private_key.public_key()

message = b"Cyber Security Laboratory"
signature = private_key.sign(message, hashes.SHA256())

print("Message:", message.decode())
print("Digital signature generated successfully.")

try:
    public_key.verify(signature, message, hashes.SHA256())
    print("Signature verification: VALID")
except InvalidSignature:
    print("Signature verification: INVALID")

modified_message = b"Modified Cyber Security Laboratory"

try:
    public_key.verify(signature, modified_message, hashes.SHA256())
    print("Modified message: VALID")
except InvalidSignature:
    print("Modified message: INVALID")
