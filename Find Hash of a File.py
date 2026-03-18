import hashlib

filename = input("Enter file name: ")

with open(filename, "rb") as f:
    file_hash = hashlib.md5(f.read()).hexdigest()

print("MD5 Hash:", file_hash)