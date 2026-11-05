import hashlib

message = input("Enter a message: ")
digest = hashlib.sha1(message.encode("utf-8")).hexdigest()

print("Original message:", message)
print("SHA-1 digest:", digest)
