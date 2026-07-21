from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from hashlib import sha256
import base64


def generate_key(password):
    return sha256(password.encode()).digest()


def decrypt_message(encrypted_data, password):
    key = generate_key(password)

    encrypted_data = base64.b64decode(encrypted_data)

    iv = encrypted_data[:16]
    ciphertext = encrypted_data[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)

    decrypted = unpad(
        cipher.decrypt(ciphertext),
        AES.block_size
    )

    return decrypted.decode()