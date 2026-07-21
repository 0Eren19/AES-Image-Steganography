from encrypt import encrypt_message
from decrypt import decrypt_message
from steganography import (
    text_to_binary,
    add_length_header,
    binary_to_text,
    embed_message,
    extract_binary,
    extract_length
)

message = "Hello World"
password = "Cyber123"

# Encrypt the message
encrypted = encrypt_message(message, password)

# Convert encrypted text to binary
binary = text_to_binary(encrypted)

# Add the 32-bit message length header
binary = add_length_header(binary)

# Hide the binary data in the image
embed_message(
    "images/sample.jpg",
    binary,
    "output/encoded_image.png"
)

# Automatically read the message length from the image
message_length = extract_length(
    "output/encoded_image.png"
)

# Extract the complete binary (header + message)
extracted_binary = extract_binary(
    "output/encoded_image.png",
    message_length + 32
)

# Remove the 32-bit header
message_binary = extracted_binary[32:]

# Convert binary back to encrypted text
encrypted_text = binary_to_text(message_binary)

# Decrypt the message
decrypted = decrypt_message(
    encrypted_text,
    password
)

print("\nOriginal Message:")
print(message)

print("\nRecovered Message:")
print(decrypted)