import hashlib # for password hashing

import os

# Salt: additional random number of characters, it is added to the password to make it more complicated.

salt = os.urandom(16) # sixteen random bytes (128 bits)

# print(hashlib.algorithms_available)
# print(hashlib.algorithms_guaranteed) # the available algorithms for hasing

hash = hashlib.pbkdf2_hmac('sha256', b'rami001@', salt, 100000)

print(hash)

import binascii
hexhash = binascii.hexlify(hash)
print(hexhash) # PBKDF2 hash of the password, hex-encoded; this is a one-way hash, not encryption, so store it together with the salt