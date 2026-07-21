import tkinter as tk
from tkinter import filedialog, messagebox

from encrypt import encrypt_message
from decrypt import decrypt_message

from steganography import (
    text_to_binary,
    binary_to_text,
    add_length_header,
    embed_message,
    extract_length,
    extract_binary
)
# -------------------------
# Create Main Window
# -------------------------
root = tk.Tk()

root.title("AES Image Steganography")
root.geometry("700x600")
root.resizable(False, False)

# -------------------------
# Title
# -------------------------
title = tk.Label(
    root,
    text="AES Image Steganography Tool",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

# -------------------------
# Selected Image Variable
# -------------------------
image_path = tk.StringVar()


# -------------------------
# Browse Function
# -------------------------
def browse_image():
    filename = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[
            ("Image Files", "*.png *.jpg *.jpeg *.bmp")
        ]
    )

    if filename:
        image_path.set(filename)
# -------------------------
# Encode Function
# -------------------------
def encode_image():

    image = image_path.get()
    message = message_text.get("1.0", tk.END).strip()
    password = password_entry.get().strip()

    if not image:
        messagebox.showerror("Error", "Please select an image.")
        return

    if not message:
        messagebox.showerror("Error", "Please enter a secret message.")
        return

    if not password:
        messagebox.showerror("Error", "Please enter a password.")
        return

    try:

        encrypted = encrypt_message(message, password)

        binary = text_to_binary(encrypted)

        binary = add_length_header(binary)

        output_file = "output/encoded_image.png"

        embed_message(
            image,
            binary,
            output_file
        )

        # Clear the message
        message_text.delete("1.0", tk.END)

        # Clear the password
        password_entry.delete(0, tk.END)

        # (Optional) Keep the selected image.
        # If you want to clear it, uncomment the next line:
        # image_path.set("")

        messagebox.showinfo(
            "Success",
            f"Message successfully hidden!\n\nSaved as:\n{output_file}"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )
# -------------------------
# Decode Function
# -------------------------
def decode_image():

    image = image_path.get()
    password = password_entry.get().strip()

    if not image:
        messagebox.showerror(
            "Error",
            "Please select an encoded image."
        )
        return

    if not password:
        messagebox.showerror(
            "Error",
            "Please enter the password."
        )
        return

    try:

        message_length = extract_length(image)

        binary = extract_binary(
            image,
            message_length + 32
        )

        binary = binary[32:]

        encrypted_text = binary_to_text(binary)

        message = decrypt_message(
            encrypted_text,
            password
        )

        # Clear previous text
        message_text.delete("1.0", tk.END)

        # Display recovered message
        message_text.insert(
            tk.END,
            message
        )

        # Clear password field
        password_entry.delete(0, tk.END)

        # Show success popup
        messagebox.showinfo(
            "Success",
            "Message recovered successfully!"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )
# -------------------------
# Browse Button
# -------------------------
browse_button = tk.Button(
    root,
    text="Browse Image",
    command=browse_image,
    width=20,
    font=("Arial", 12)
)

browse_button.pack(pady=10)
# -------------------------
# Image Path Label
# -------------------------
image_label = tk.Label(
    root,
    textvariable=image_path,
    wraplength=600,
    fg="blue"
)

image_label.pack()

# -------------------------
# Secret Message Label
# -------------------------
message_label = tk.Label(
    root,
    text="Secret Message",
    font=("Arial", 12, "bold")
)

message_label.pack(pady=(20, 5))

# -------------------------
# Secret Message Text Box
# -------------------------
message_text = tk.Text(
    root,
    width=60,
    height=6,
    font=("Arial", 11)
)

message_text.pack()

# -------------------------
# Password Label
# -------------------------
password_label = tk.Label(
    root,
    text="Password",
    font=("Arial", 12, "bold")
)

password_label.pack(pady=(20, 5))

# -------------------------
# Password Entry
# -------------------------
password_entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 11),
    show="*"
)

password_entry.pack()

# -------------------------
# Encode Button
# -------------------------
encode_button = tk.Button(
    root,
    text="Encode",
    width=15,
    font=("Arial", 12),
    command=encode_image
)

encode_button.pack(pady=15)

# -------------------------
# Decode Button
# -------------------------
decode_button = tk.Button(
    root,
    text="Decode",
    width=15,
    font=("Arial", 12),
    command=decode_image
)

decode_button.pack()

# -------------------------
# Run Application
# -------------------------
root.mainloop()