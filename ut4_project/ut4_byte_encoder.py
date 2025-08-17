# ut4_byte_encoder.py
from ut4_table import UT4_ENCODING_TABLE, ESCAPE_PREFIX

def encode(input_text):
    bitstream = ''
    for char in input_text:
        if char in UT4_ENCODING_TABLE:
            bitstream += UT4_ENCODING_TABLE[char]
        else:
            fallback_code = ESCAPE_PREFIX + format(ord(char), '016b')
            bitstream += fallback_code

    # Pad bitstream to multiple of 8 bits
    padding_length = (8 - len(bitstream) % 8) % 8
    bitstream += '0' * padding_length

    # Pack bits into bytes
    byte_array = bytearray()
    for i in range(0, len(bitstream), 8):
        byte = bitstream[i:i+8]
        byte_array.append(int(byte, 2))

    # Return bytes and padding length (needed for decoding)
    return bytes(byte_array), padding_length
