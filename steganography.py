from PIL import Image


def open_image(image_path):
    return Image.open(image_path)


def text_to_binary(text):
    binary = ""

    for character in text:
        binary += format(ord(character), "08b")

    return binary


def add_length_header(binary_data):

    length = len(binary_data)

    # Store message length in first 32 bits
    header = format(length, "032b")

    return header + binary_data


def modify_pixel_value(value, bit):

    if bit == "1":
        return value | 1
    else:
        return value & ~1


def embed_message(image_path, binary_data, output_path):

    image = Image.open(image_path)
    image = image.convert("RGB")

    pixels = image.load()

    width, height = image.size

    data_index = 0

    max_capacity = width * height * 3

    if len(binary_data) > max_capacity:
        raise ValueError("Message is too large for this image")


    for y in range(height):
        for x in range(width):

            if data_index >= len(binary_data):
                break

            r, g, b = pixels[x, y]


            # Red Channel
            if data_index < len(binary_data):
                r = modify_pixel_value(
                    r,
                    binary_data[data_index]
                )
                data_index += 1


            # Green Channel
            if data_index < len(binary_data):
                g = modify_pixel_value(
                    g,
                    binary_data[data_index]
                )
                data_index += 1


            # Blue Channel
            if data_index < len(binary_data):
                b = modify_pixel_value(
                    b,
                    binary_data[data_index]
                )
                data_index += 1


            pixels[x, y] = (r, g, b)


    image.save(output_path)


    return output_path



def extract_length(image_path):

    image = Image.open(image_path)

    image = image.convert("RGB")

    pixels = image.load()

    binary_length = ""

    count = 0


    for y in range(image.height):

        for x in range(image.width):

            if count >= 32:
                break


            r, g, b = pixels[x, y]


            if count < 32:
                binary_length += str(r & 1)
                count += 1


            if count < 32:
                binary_length += str(g & 1)
                count += 1


            if count < 32:
                binary_length += str(b & 1)
                count += 1


        if count >= 32:
            break


    return int(binary_length, 2)



def extract_binary(image_path, length):

    image = Image.open(image_path)

    image = image.convert("RGB")

    pixels = image.load()

    binary_data = ""

    data_index = 0


    for y in range(image.height):

        for x in range(image.width):

            if data_index >= length:
                break


            r, g, b = pixels[x, y]


            if data_index < length:
                binary_data += str(r & 1)
                data_index += 1


            if data_index < length:
                binary_data += str(g & 1)
                data_index += 1


            if data_index < length:
                binary_data += str(b & 1)
                data_index += 1


        if data_index >= length:
            break


    return binary_data



def binary_to_text(binary_data):

    text = ""

    for i in range(0, len(binary_data), 8):

        byte = binary_data[i:i + 8]

        text += chr(int(byte, 2))

    return text