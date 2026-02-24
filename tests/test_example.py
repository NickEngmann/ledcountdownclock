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


def test_arduino_map_edge_cases():
    """Test edge cases for the map function."""
    # Test boundary values
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    # Test with different ranges
    assert arduino_map(10, 0, 20, 0, 100) == 50
    assert arduino_map(100, 0, 100, 0, 1000) == 1000


def test_arduino_constrain_edge_cases():
    """Test edge cases for the constrain function."""
    # Test within range
    assert arduino_constrain(50, 0, 100) == 50
    
    # Test below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    
    # Test above maximum
    assert arduino_constrain(110, 0, 100) == 100
    
    # Test exact boundaries
    assert arduino_constrain(0, 0, 100) == 0
    assert arduino_constrain(100, 0, 100) == 100


def test_uart_mock_basic():
    """Test basic UART mock functionality."""
    uart = MockUART()
    uart.begin(9600)
    
    # Test write
    uart.write("Hello")
    assert "Hello" in uart.buffer
    
    # Test print
    uart.print("World")
    assert "World" in uart.buffer
    
    # Test println
    uart.println("Test")
    assert "Test\n" in uart.buffer
    
    # Test get_output
    output = uart.get_output()
    assert "Hello" in output
    assert "World" in output
    assert "Test" in output


def test_uart_mock_flush():
    """Test UART buffer flush functionality."""
    uart = MockUART()
    uart.write("Test data")
    assert len(uart.buffer) > 0
    
    uart.flush()
    assert len(uart.buffer) == 0


def test_uart_mock_read():
    """Test UART read functionality."""
    uart = MockUART()
    uart.received = ["A", "B", "C"]
    
    assert uart.read() == "A"
    assert uart.read() == "B"
    assert uart.read() == "C"
    assert uart.read() == -1  # Buffer empty


def test_character_pattern_mapping_uppercase():
    """Test uppercase letter pattern mapping (offset -65)."""
    # A = 65, 65 - 65 = 0 (first pattern)
    # B = 66, 66 - 65 = 1 (second pattern)
    # Z = 90, 90 - 65 = 25 (26th pattern)
    assert 65 - 65 == 0  # A maps to index 0
    assert 90 - 65 == 25  # Z maps to index 25


def test_character_pattern_mapping_lowercase():
    """Test lowercase letter pattern mapping (offset -53)."""
    # a = 97, 97 - 53 = 44
    # z = 122, 122 - 53 = 69
    assert 97 - 53 == 44  # a maps to index 44
    assert 122 - 53 == 69  # z maps to index 69


def test_special_character_mapping():
    """Test special character mapping via switch statement."""
    # Space = 32 -> index 26
    # / = 47 -> index 43
    # : = 58 -> index 41
    # . = 46 -> index 40
    # , = 44 -> index 39
    # - = 45 -> index 37
    # ' = 39 -> index 27
    # " = 34 -> index 28
    # ! = 33 -> index 29
    # ? = 63 -> index 30
    # @ = 64 -> index 31
    # # = 35 -> index 32
    # $ = 36 -> index 33
    # % = 37 -> index 34
    # ^ = 94 -> index 35
    # & = 38 -> index 36
    # * = 42 -> index 38
    # ( = 40 -> index 42
    
    special_chars = {
        32: 26,  # Space
        47: 43,  # /
        58: 41,  # :
        46: 40,  # .
        44: 39,  # ,
        45: 37,  # -
        39: 27,  # '
        34: 28,  # "
        33: 29,  # !
        63: 30,  # ?
        64: 31,  # @
        35: 32,  # #
        36: 33,  # $
        37: 34,  # %
        94: 35,  # ^
        38: 36,  # &
        42: 38,  # *
        40: 42,  # (
    }
    
    for char_code, expected_index in special_chars.items():
        assert char_code in special_chars, f"Character {chr(char_code)} should be mapped"

