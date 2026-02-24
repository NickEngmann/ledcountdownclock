"""test_example.py — Tests for LED Countdown Clock embedded system.

C/C++ source files cannot be imported in Python. Instead:
1. Read .c/.cpp/.h files to understand the algorithms
2. Re-implement the core logic in Python
3. Test with pytest

See embedded_mocks.py for I2C/SPI/UART/GPIO mocks.
"""
import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART


def test_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_value_mapping_edge_cases():
    """Test edge cases for value mapping."""
    # Test minimum input maps to minimum output
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    # Test maximum input maps to maximum output
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    # Test middle input maps to middle output
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_constrain_function():
    """Test that constrain function works correctly."""
    # Test value within range
    assert arduino_constrain(50, 0, 100) == 50
    # Test value below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    # Test value above maximum
    assert arduino_constrain(150, 0, 100) == 100


def test_uart_mock():
    """Test the UART mock functionality."""
    uart = MockUART()
    
    # Test write functionality
    assert uart.write("Hello") == 5
    assert uart.received == b"Hello"
    
    # Test push_data and available
    uart.push_data("World")
    assert uart.available() == 5
    
    # Test read functionality
    assert uart.read(2) == b"Wo"
    assert uart.available() == 3
    
    # Test read all remaining
    assert uart.read() == b"rld"
    assert uart.available() == 0


def test_uart_mock_string_handling():
    """Test UART mock handles both string and bytes."""
    uart = MockUART()
    
    # Test with string
    uart.write("Test")
    assert uart.received == b"Test"
    
    # Test with bytes
    uart.write(b"123")
    assert uart.received == b"Test123"


# Character patterns for digits 0-9 (simplified representation)
# These would be extracted from the .ino file character definitions
DIGIT_PATTERNS = {
    '0': 0x7E,  # 0b01111110
    '1': 0x30,  # 0b00110000
    '2': 0x6D,  # 0b01101101
    '3': 0x79,  # 0b01111001
    '4': 0x33,  # 0b00110011
    '5': 0x5B,  # 0b01011011
    '6': 0x5F,  # 0b01011111
    '7': 0x70,  # 0b01110000
    '8': 0x7F,  # 0b01111111
    '9': 0x7B,  # 0b01111011
}


def test_digit_pattern_validation():
    """Test that all digit patterns are valid 7-segment patterns."""
    for digit, pattern in DIGIT_PATTERNS.items():
        # Each pattern should be a valid byte (0-255)
        assert 0 <= pattern <= 255, f"Pattern for digit {digit} is out of range"
        # Each pattern should have at least one segment lit
        assert pattern != 0, f"Pattern for digit {digit} has no segments lit"


def test_digit_pattern_consistency():
    """Test that similar digits have similar patterns."""
    # 1, 4, 7 should have fewer segments lit (more minimal patterns)
    minimal_segments = {'1', '4', '7'}
    for digit in minimal_segments:
        pattern = DIGIT_PATTERNS[digit]
        # Count segments lit (bits set to 1)
        segments_lit = bin(pattern).count('1')
        # These should have relatively few segments lit
        assert segments_lit <= 4, f"Digit {digit} has too many segments lit: {segments_lit}"


def test_uart_mock_empty_state():
    """Test UART mock initial state."""
    uart = MockUART()
    assert uart.available() == 0
    assert uart.read() == b""
    assert uart.received == b""
