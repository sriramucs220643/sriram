import hashlib

message = input("Enter a message: ")
digest = hashlib.md5(message.encode("utf-8")).hexdigest()

print("Original message:", message)
print("MD5 digest:", digest)
