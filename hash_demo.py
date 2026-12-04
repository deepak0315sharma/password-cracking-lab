import hashlib, os

p = "password123"
s = os.urandom(8).hex()
print("MD5:", hashlib.md5(p.encode()).hexdigest())
print("Salt:", s)
print("Salted SHA256:", hashlib.sha256((s + p).encode()).hexdigest())
print("PBKDF2:", hashlib.pbkdf2_hmac("sha256", p.encode(), s.encode(), 50000).hex())
