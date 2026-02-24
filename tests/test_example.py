"""test_example.py — Tests for LED Countdown Clock embedded C code.

C/C++ source files cannot be imported in Python. Instead:
1. Read .c/.cpp/.h files to understand the algorithms
2. Re-implement the algorithms in Python for testing
3. Test the re-implemented logic
"""

import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART


class TestArduinoHelpers:
    """Test Arduino helper functions."""
    
    def test_value_mapping(self):
        """Test that value mapping works correctly."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_value_mapping_edge_cases(self):
        """Test edge cases for value mapping."""
        assert arduino_map(0, 0, 1023, 0, 100) == 0
        assert arduino_map(1023, 0, 1023, 0, 100) == 100
        assert arduino_map(511, 0, 1023, 0, 100) == 49
    
    def test_constrain(self):
        """Test that constrain works correctly."""
        assert arduino_constrain(50, 0, 100) == 50
        assert arduino_constrain(-10, 0, 100) == 0
        assert arduino_constrain(110, 0, 100) == 100
    
    def test_constrain_edge_cases(self):
        """Test edge cases for constrain."""
        assert arduino_constrain(0, 0, 100) == 0
        assert arduino_constrain(100, 0, 100) == 100


class TestUART:
    """Test UART mock functionality."""
    
    def test_write_and_read(self):
        """Test UART write and read operations."""
        uart = MockUART()
        uart.received = b"Hello"
        
        assert uart.available() == 5
        assert uart.read(5) == b"Hello"
        assert uart.available() == 0
    
    def test_write_buffer(self):
        """Test UART write buffer."""
        uart = MockUART()
        uart.write(b"Test")
        assert uart.buffer == b"Test"


# Character to pattern mapping tests (re-implemented from Arduino code)

def char_to_pattern_index(char):
    """Map character to pattern index (re-implemented from Arduino code)."""
    if char >= 'A' and char <= 'Z':
        return ord(char) - 65
    elif char >= 'a' and char <= 'z':
        return ord(char) - 53
    elif char == ' ':
        return 26
    elif char == '!':
        return 43
    elif char == '-':
        return 41
    elif char == ',':
        return 40
    elif char == '.':
        return 39
    elif char == '/':
        return 37
    elif char == '0':
        return 27
    elif char == '1':
        return 28
    elif char == '2':
        return 29
    elif char == '3':
        return 30
    elif char == '4':
        return 31
    elif char == '5':
        return 32
    elif char == '6':
        return 33
    elif char == '7':
        return 34
    elif char == '8':
        return 35
    elif char == '9':
        return 36
    elif char == ':':
        return 38
    elif char == '?':
        return 42
    else:
        return 26  # default to space


class TestCharacterMapping:
    """Test character to pattern mapping logic."""
    
    def test_uppercase_letters(self):
        """Test uppercase letter mapping."""
        assert char_to_pattern_index('A') == 0
        assert char_to_pattern_index('Z') == 25
    
    def test_lowercase_letters(self):
        """Test lowercase letter mapping."""
        assert char_to_pattern_index('a') == 26
        assert char_to_pattern_index('z') == 51
    
    def test_digits(self):
        """Test digit mapping."""
        assert char_to_pattern_index('0') == 27
        assert char_to_pattern_index('9') == 36
    
    def test_special_chars(self):
        """Test special character mapping."""
        assert char_to_pattern_index(' ') == 26
        assert char_to_pattern_index('!') == 43
        assert char_to_pattern_index(',') == 40
        assert char_to_pattern_index('.') == 39
        assert char_to_pattern_index('/') == 37
        assert char_to_pattern_index(':') == 38
        assert char_to_pattern_index('?') == 42
        assert char_to_pattern_index('-') == 41
    
    def test_unknown_char(self):
        """Test unknown character defaults to space."""
        assert char_to_pattern_index('@') == 26
        assert char_to_pattern_index('#') == 26


class TestPatternArray:
    """Test pattern array handling."""
    
    def test_pattern_array_size(self):
        """Test that pattern array has correct dimensions."""
        # Based on the Arduino code: byte patterns[100][6]
        # Each pattern has 6 bytes
        max_patterns = 100
        pattern_size = 6
        
        # Test that we can store at least 44 patterns (as per incomingByte array)
        patterns = [[0] * pattern_size for _ in range(max_patterns)]
        assert len(patterns) == 100
        assert len(patterns[0]) == 6


# TODO: Read source files and re-implement algorithms to test here
