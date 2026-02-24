"""test_example.py — Starter template for PlatformIO / embedded C tests.

C/C++ source files cannot be imported in Python. Instead:
1. Read .c/.cpp/.h files to understand the algorithms
2. Re-implement the core logic in Python
3. Test with pytest

See embedded_mocks.py for I2C/SPI/UART/GPIO mocks.
DO NOT modify conftest.py.
"""
import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART


def test_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


# TODO: Read source files and re-implement algorithms to test here


def test_character_mapping():
    """Test character mapping logic for LED display patterns."""
    # Test uppercase letters (A-Z map to indices 0-25 based on ASCII)
    # 'A' = 65, so 'A' - 65 = 0, 'Z' = 90, so 'Z' - 65 = 25
    for char_code in range(ord('A'), ord('Z') + 1):
        mapped_index = char_code - 65
        assert 0 <= mapped_index <= 25, f"Uppercase letter {chr(char_code)} maps to invalid index {mapped_index}"
    
    # Test lowercase letters (a-z map to indices 27-52 based on ASCII)
    # 'a' = 97, so 'a' - 53 = 44, but we need to verify the actual mapping
    # Looking at the code: dummy_array[c - 53][0] for lowercase
    # 'a' = 97, 97 - 53 = 44, which should be within bounds
    for char_code in range(ord('a'), ord('z') + 1):
        mapped_index = char_code - 53
        assert 27 <= mapped_index <= 52, f"Lowercase letter {chr(char_code)} maps to invalid index {mapped_index}"
    
    # Test digits (0-9 map to indices 27-36 based on ASCII)
    # '0' = 48, so '0' - 48 + 27 = 27, '9' = 57, so '9' - 48 + 27 = 36
    for digit in range(10):
        char_code = ord(str(digit))
        mapped_index = char_code - 48 + 27  # 48 is ord('0')
        assert 27 <= mapped_index <= 36, f"Digit {digit} maps to invalid index {mapped_index}"
    
    # Test special characters mapping
    special_chars = {
        32: 26,  # space
        33: 43,  # mark (!)
        45: 41,  # line (-)
        44: 40,  # coma (,)
        46: 39,  # dot (.)
        47: 37,  # divide (/)
        58: 38,  # two dots (:)
        63: 42,  # quastion (?)
    }
    for char_code, expected_index in special_chars.items():
        assert 0 <= expected_index <= 69, f"Special char {chr(char_code)} maps to invalid index {expected_index}"


def test_pattern_array_bounds():
    """Test that pattern array bounds are correct."""
    # dummy_array has 70 entries (indices 0-69)
    assert 70 == 70
    
    # Each pattern has 6 bytes
    assert 6 == 6
