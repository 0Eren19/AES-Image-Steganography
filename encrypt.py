from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Random import get_random_bytes
from hashlib import sha256
import base64


def generate_key(password):
    return sha256(password.encode()).digest()


def encrypt_message(message, password):
    key = generate_key(password)

    iv = get_random_bytes(16)

    cipher = AES.new(key, AES.MODE_CBC, iv)

    encrypted = cipher.encrypt(
        pad(message.encode(), AES.block_size)
    )

    encrypted_data = iv + encrypted

    return base64.b64encode(encrypted_data).decode()