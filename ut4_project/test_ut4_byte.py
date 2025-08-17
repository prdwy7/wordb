# test_ut4_byte.py
import sys
import os

def test_round_trip(text, encode_func, decode_func):
    print(f"Testing with: '{text}'")

    byte_data, padding_length = encode_func(text)
    decoded_text = decode_func(byte_data, padding_length)

    print(f"Original:  '{text}'")
    print(f"Decoded:   '{decoded_text}'")
    # print(f"Encoded:   {byte_data.hex()}, padding: {padding_length}")

    assert decoded_text == text, f"FAIL: Round trip failed for '{text}'"
    print(f"PASS: Round trip for '{text}'")
    print("-" * 20)

if __name__ == "__main__":
    # Add project directory to path to allow imports from ut4_project
    # This assumes the script is run from the root of the repository.
    # This is to ensure that the local ut4_project is imported.
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

    from ut4_project.ut4_byte_encoder import encode
    from ut4_project.ut4_byte_decoder import decode

    # Basic tests
    test_round_trip("Hello World!", encode, decode)
    test_round_trip("The quick brown fox jumps over the lazy dog 1234567890.", encode, decode)

    # Tests with characters that need escaping.
    test_round_trip("Special chars: `^&*()", encode, decode)

    # Test with unicode characters that need escaping
    test_round_trip("Unicode test: Ω≈ç√∫˜µ≤≥÷", encode, decode)

    # Simple cases that failed before
    test_round_trip("a", encode, decode)
    test_round_trip("t", encode, decode)
    test_round_trip("at", encode, decode)

    print("\nAll tests passed!")
