import os
from filecrypt_core import encrypt_file, decrypt_file

def batch_encrypt(file_paths, password, overwrite=False):
    """
    Encrypt multiple files.
    overwrite=True -> overwrite original file
    overwrite=False -> save as filename.fenc
    """
    for file in file_paths:
        if overwrite:
            out_path = file
        else:
            out_path = file + ".fenc"
        try:
            encrypt_file(file, out_path, password)
            print(f"Encrypted: {file} → {out_path}")
        except Exception as e:
            print(f"Failed to encrypt {file}: {e}")

def batch_decrypt(file_paths, password, overwrite=False):
    """
    Decrypt multiple files.
    overwrite=True -> overwrite original file
    overwrite=False -> save as original filename (removing .fenc)
    """
    for file in file_paths:
        if file.endswith(".fenc"):
            filename = file[:-5] if not overwrite else file
        else:
            filename = file
        out_path = filename if overwrite else filename
        try:
            decrypt_file(file, out_path, password)
            print(f"Decrypted: {file} → {out_path}")
        except Exception as e:
            print(f"Failed to decrypt {file}: {e}")



