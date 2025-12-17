import os
import struct
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# File header constants
MAGIC = b'FENC'      # Magic bytes to identify encrypted file
VERSION = 1
SALT_SIZE = 16
NONCE_SIZE = 12
ITERATIONS = 200_000
KEY_LEN = 32
HEADER_FMT = '>4sB16sI12s'   # magic, version, salt, iterations, nonce
HEADER_SIZE = struct.calcsize(HEADER_FMT)  # ensures consistency

# Key derivation
def derive_key(password: str, salt: bytes, iterations: int = ITERATIONS) -> bytes:
    password_bytes = password.encode('utf-8')
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_LEN,
        salt=salt,
        iterations=iterations,
    )
    return kdf.derive(password_bytes)

# Encrypt a file
def encrypt_file(in_path: str, out_path: str, password: str):
    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)
    key = derive_key(password, salt)
    aesgcm = AESGCM(key)

    with open(in_path, 'rb') as f_in:
        plaintext = f_in.read()

    ciphertext = aesgcm.encrypt(nonce, plaintext, None)

    # Pack header in one go
    header = struct.pack(HEADER_FMT, MAGIC, VERSION, salt, ITERATIONS, nonce)
    with open(out_path, 'wb') as f_out:
        f_out.write(header)
        f_out.write(ciphertext)

# Decrypt a file
def decrypt_file(in_path: str, out_path: str, password: str):
    with open(in_path, 'rb') as f_in:
        header = f_in.read(HEADER_SIZE)
        if len(header) != HEADER_SIZE:
            raise ValueError("Invalid or incomplete file.")
        magic, ver, salt, iterations, nonce = struct.unpack(HEADER_FMT, header)
        if magic != MAGIC:
            raise ValueError("Invalid file format.")
        ciphertext = f_in.read()

    key = derive_key(password, salt, iterations)
    aesgcm = AESGCM(key)

    try:
        plaintext = aesgcm.decrypt(nonce, ciphertext, None)
    except Exception:
        raise ValueError("Incorrect password or file corrupted.")

    with open(out_path, 'wb') as f_out:
        f_out.write(plaintext)

