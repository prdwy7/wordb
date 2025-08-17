# ut4_byte_decoder.py
from .ut4_table import UT4_DECODING_TABLE, ESCAPE_PREFIX

def decode(byte_data, padding_length):
    """
    Decodes a byte stream compressed with UT-4 into a string.
    This decoder is designed for a prefix-free code table, reading the
    stream bit-by-bit.
    """
    bitstream = ''.join(f'{byte:08b}' for byte in byte_data)
    if padding_length > 0:
        bitstream = bitstream[:-padding_length]

    output = []
    buffer = ""
    i = 0
    while i < len(bitstream):
        # The escape prefix should also be prefix-free relative to other codes.
        # We check it first.
        if bitstream[i:].startswith(ESCAPE_PREFIX):
            prefix_len = len(ESCAPE_PREFIX)
            codepoint_len = 16

            # Ensure there are enough bits for the full escape sequence
            if i + prefix_len + codepoint_len <= len(bitstream):
                codepoint_start = i + prefix_len
                codepoint_end = codepoint_start + codepoint_len
                codepoint_bits = bitstream[codepoint_start:codepoint_end]
                output.append(chr(int(codepoint_bits, 2)))
                i += prefix_len + codepoint_len
                buffer = "" # Reset buffer after handling escape
                continue
            else:
                # Incomplete escape sequence at the end of the stream. Stop decoding.
                break

        buffer += bitstream[i]
        i += 1
        if buffer in UT4_DECODING_TABLE:
            output.append(UT4_DECODING_TABLE[buffer])
            buffer = ""

    return "".join(output)
