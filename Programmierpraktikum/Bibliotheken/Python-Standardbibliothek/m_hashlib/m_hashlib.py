import hashlib


# A1
print("available algorithms:", hashlib.algorithms_available)


# A2
hash = hashlib.sha256()


# A3
hash.update("ProPra".encode())
digest1 = hash.hexdigest()
print("1. ProPra SHA-256:\t", digest1)


# A4
hash2 = hashlib.sha256()
hash2.update("ProPra ".encode())
digest2 = hash2.hexdigest()
print("2. added a space:\t", digest2)


# A5
identical = sum(1 for a, b in zip(digest1, digest2) if a == b)
expected = len(digest1) / 16
print("3. identical digits: expected: ", expected, "; found: ", identical)


# A6
hash_ab = hashlib.sha256()
hash_ab.update("ProPra FU Berlin".encode())

hash.update(" FU Berlin".encode())

print("4. u(a); u(b) = u(a + b):\t", hash.hexdigest() == hash_ab.hexdigest())


# A8
file_digest = hashlib.file_digest(open("m_hashlib.txt", "rb"), "sha256")
print("5. file checksum:\t", file_digest.hexdigest())