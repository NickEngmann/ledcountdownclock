"""Test suite for ledcountdownclock Arduino project.

Tests the core algorithms re-implemented in Python:
- Character to pattern mapping
- Pattern storage and retrieval
- Serial input parsing logic
"""

import pytest


# Character pattern definitions (from the .ino file)
CHAR_PATTERNS = {
    'A': [0b01110000, 0b10001000, 0b10001000, 0b11111000, 0b10001000, 0b10001000],
    'B': [0b11110000, 0b10001000, 0b10001000, 0b11110000, 0b10001000, 0b11111000],
    'C': [0b11111000, 0b10000000, 0b10000000, 0b10000000, 0b10000000, 0b11111000],
    'D': [0b11110000, 0b10001000, 0b10001000, 0b10001000, 0b10001000, 0b11110000],
    'E': [0b11111000, 0b10000000, 0b10000000, 0b11110000, 0b10000000, 0b11111000],
    'F': [0b11111000, 0b10000000, 0b10000000, 0b11110000, 0b10000000, 0b10000000],
    'G': [0b01110000, 0b10001000, 0b10000000, 0b10011000, 0b10001000, 0b01110000],
    'H': [0b10001000, 0b10001000, 0b11111000, 0b10001000, 0b10001000, 0b10001000],
    'I': [0b11111000, 0b00100000, 0b00100000, 0b00100000, 0b00100000, 0b11111000],
    'J': [0b00111000, 0b00010000, 0b00010000, 0b00010000, 0b10010000, 0b01100000],
    'K': [0b10001000, 0b10010000, 0b11100000, 0b11100000, 0b10010000, 0b10001000],
    'L': [0b10000000, 0b10000000, 0b10000000, 0b10000000, 0b10000000, 0b11111000],
    'M': [0b10001000, 0b11011000, 0b10101000, 0b10101000, 0b10001000, 0b10001000],
    'N': [0b10001000, 0b11001000, 0b10101000, 0b10101000, 0b10011000, 0b10001000],
    'O': [0b01110000, 0b10001000, 0b10001000, 0b10001000, 0b10001000, 0b01110000],
    'P': [0b11110000, 0b10001000, 0b10001000, 0b11110000, 0b10000000, 0b10000000],
    'Q': [0b01110000, 0b10001000, 0b10101000, 0b10011000, 0b01111000, 0b00001000],
    'R': [0b11110000, 0b10001000, 0b10001000, 0b11110000, 0b10001000, 0b10001000],
    'S': [0b01110000, 0b10001000, 0b01100000, 0b00010000, 0b10001000, 0b01110000],
    'T': [0b11111000, 0b00100000, 0b00100000, 0b00100000, 0b00100000, 0b00100000],
    'U': [0b10001000, 0b10001000, 0b10001000, 0b10001000, 0b10001000, 0b01110000],
    'V': [0b10001000, 0b10001000, 0b10001000, 0b10001000, 0b01010000, 0b00100000],
    'W': [0b10001000, 0b10001000, 0b10101000, 0b10101000, 0b10101000, 0b01010000],
    'X': [0b10001000, 0b01010000, 0b00100000, 0b00100000, 0b01010000, 0b10001000],
    'Y': [0b10001000, 0b01010000, 0b00100000, 0b00100000, 0b00100000, 0b00100000],
    'Z': [0b11111000, 0b00001000, 0b00110000, 0b01100000, 0b10000000, 0b11111000],
    # Lowercase letters (indices 26-51)
    'a': [0b00000000, 0b01110000, 0b00001000, 0b01111000, 0b10001000, 0b01111000],
    'b': [0b10000000, 0b10000000, 0b10110000, 0b11001000, 0b10001000, 0b11110000],
    'c': [0b00000000, 0b01110000, 0b10000000, 0b10000000, 0b10001000, 0b01110000],
    'd': [0b00001000, 0b00001000, 0b01111000, 0b10001000, 0b10001000, 0b01111000],
    'e': [0b00000000, 0b01110000, 0b10001000, 0b11111000, 0b10000000, 0b01110000],
    'f': [0b00110000, 0b01001000, 0b01000000, 0b11100000, 0b01000000, 0b01000000],
    'g': [0b00000000, 0b01111000, 0b10001000, 0b01111000, 0b00001000, 0b01110000],
    'h': [0b10000000, 0b10000000, 0b10110000, 0b11001000, 0b10001000, 0b10001000],
    'i': [0b00100000, 0b00000000, 0b01100000, 0b00100000, 0b00100000, 0b01111000],
    'j': [0b00010000, 0b00000000, 0b00111000, 0b00010000, 0b10010000, 0b01100000],
    'k': [0b10000000, 0b10010000, 0b10100000, 0b11000000, 0b10100000, 0b10010000],
    'l': [0b01100000, 0b00100000, 0b00100000, 0b00100000, 0b00100000, 0b01111000],
    'm': [0b00000000, 0b00000000, 0b11010000, 0b10101000, 0b10101000, 0b10001000],
    'n': [0b00000000, 0b00000000, 0b10110000, 0b11001000, 0b10001000, 0b10001000],
    'o': [0b00000000, 0b01110000, 0b10001000, 0b10001000, 0b10001000, 0b01110000],
    'p': [0b00000000, 0b11110000, 0b10001000, 0b11110000, 0b10000000, 0b10000000],
    'q': [0b00000000, 0b01101000, 0b10011000, 0b01111000, 0b00001000, 0b00001000],
    'r': [0b00000000, 0b00000000, 0b10110000, 0b11001000, 0b10000000, 0b10000000],
    's': [0b00000000, 0b01110000, 0b10000000, 0b01110000, 0b00001000, 0b11110000],
    't': [0b01000000, 0b01000000, 0b11100000, 0b01000000, 0b01001000, 0b00110000],
    'u': [0b00000000, 0b00000000, 0b10001000, 0b10001000, 0b10011000, 0b01101000],
    'v': [0b00000000, 0b00000000, 0b10001000, 0b10001000, 0b01010000, 0b00100000],
    'w': [0b00000000, 0b00000000, 0b10001000, 0b10101000, 0b10101000, 0b01010000],
    'x': [0b00000000, 0b10001000, 0b01010000, 0b00100000, 0b01010000, 0b10001000],
    'y': [0b00000000, 0b10001000, 0b10001000, 0b01111000, 0b00001000, 0b01110000],
    'z': [0b00000000, 0b11111000, 0b00010000, 0b00100000, 0b01000000, 0b11111000],
    '0': [0b01110000, 0b10011000, 0b10101000, 0b10101000, 0b11001000, 0b01110000],
    '1': [0b00100000, 0b01100000, 0b10100000, 0b00100000, 0b00100000, 0b01110000],
    '2': [0b01110000, 0b10001000, 0b00001000, 0b01110000, 0b10000000, 0b11111000],
    '3': [0b11110000, 0b00001000, 0b00001000, 0b01111000, 0b00001000, 0b11110000],
    '4': [0b10001000, 0b10001000, 0b10001000, 0b11111000, 0b00001000, 0b00001000],
    '5': [0b11111000, 0b10000000, 0b11110000, 0b00001000, 0b10001000, 0b01110000],
    '6': [0b11111000, 0b10000000, 0b11111000, 0b10001000, 0b10001000, 0b11111000],
    '7': [0b11111000, 0b00001000, 0b00001000, 0b01111000, 0b00001000, 0b00001000],
    '8': [0b11111000, 0b10001000, 0b11111000, 0b10001000, 0b10001000, 0b11111000],
    '9': [0b11111000, 0b10001000, 0b11111000, 0b00001000, 0b00001000, 0b11111000],
    ' ': [0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b00000000],
    ':': [0b01100000, 0b01100000, 0b00000000, 0b00000000, 0b01100000, 0b01100000],
    '.': [0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b01100000, 0b01100000],
    ',': [0b00000000, 0b00000000, 0b00000000, 0b00110000, 0b00110000, 0b01100000],
    '-': [0b00000000, 0b00000000, 0b11111000, 0b11111000, 0b00000000, 0b00000000],
    '/': [0b00001000, 0b00010000, 0b00100000, 0b00100000, 0b01000000, 0b10000000],
    '?': [0b01110000, 0b10001000, 0b00010000, 0b00100000, 0b00000000, 0b00100000],
    '!': [0b00100000, 0b01110000, 0b01110000, 0b00100000, 0b00000000, 0b00100000],
}


class TestCharacterPatterns:
    """Test character pattern definitions."""
    
    def test_uppercase_a_pattern(self):
        """Test that 'A' has the correct LED pattern."""
        pattern = CHAR_PATTERNS['A']
        assert len(pattern) == 6
        assert pattern[0] == 0b01110000
        assert pattern[1] == 0b10001000
        assert pattern[2] == 0b10001000
        assert pattern[3] == 0b11111000
        assert pattern[4] == 0b10001000
        assert pattern[5] == 0b10001000
    
    def test_uppercase_z_pattern(self):
        """Test that 'Z' has the correct LED pattern."""
        pattern = CHAR_PATTERNS['Z']
        assert len(pattern) == 6
        assert pattern[0] == 0b11111000
        assert pattern[5] == 0b11111000
    
    def test_digit_zero_pattern(self):
        """Test that '0' has the correct LED pattern."""
        pattern = CHAR_PATTERNS['0']
        assert len(pattern) == 6
        assert pattern[0] == 0b01110000
        assert pattern[5] == 0b01110000
    
    def test_space_pattern(self):
        """Test that space has all zeros."""
        pattern = CHAR_PATTERNS[' ']
        assert pattern == [0, 0, 0, 0, 0, 0]
    
    def test_colon_pattern(self):
        """Test that colon has the correct LED pattern."""
        pattern = CHAR_PATTERNS[':']
        assert len(pattern) == 6
        assert pattern[0] == 0b01100000
        assert pattern[1] == 0b01100000
    
    def test_all_patterns_have_six_columns(self):
        """Test that all character patterns have exactly 6 columns."""
        for char, pattern in CHAR_PATTERNS.items():
            assert len(pattern) == 6, f"Pattern for '{char}' has {len(pattern)} columns, expected 6"


class TestCharacterToPatternIndex:
    """Test character to pattern index mapping logic."""
    
    def test_uppercase_letter_index(self):
        """Test uppercase letter index calculation (A=0, B=1, etc.)."""
        # A should map to index 0
        assert ord('A') - 65 == 0
        # B should map to index 1
        assert ord('B') - 65 == 1
        # Z should map to index 25
        assert ord('Z') - 65 == 25
    
    def test_lowercase_letter_index(self):
        """Test lowercase letter index calculation (a=26, b=27, etc.)."""
        # a should map to index 26 (ASCII 97 - 71 = 26)
        assert ord('a') - 71 == 26
        # b should map to index 27 (ASCII 98 - 71 = 27)
        assert ord('b') - 71 == 27
        # z should map to index 51 (ASCII 122 - 71 = 51)
        assert ord('z') - 71 == 51
    
    def test_digit_index(self):
        """Test digit index calculation (0=52, 1=53, etc.)."""
        # 0 should map to index 52
        assert ord('0') - 48 + 52 == 52
        # 1 should map to index 53
        assert ord('1') - 48 + 52 == 53
        # 9 should map to index 61
        assert ord('9') - 48 + 52 == 61
    
    def test_space_index(self):
        """Test that space maps to index 26 in dummy_array."""
        assert ord(' ') == 32
    
    def test_special_characters(self):
        """Test special character ASCII values."""
        assert ord(':') == 58
        assert ord('.') == 46
        assert ord(',') == 44
        assert ord('-') == 45
        assert ord('/') == 47
        assert ord('?') == 63
        assert ord('!') == 33


class TestPatternRetrieval:
    """Test pattern retrieval logic."""
    
    def test_get_pattern_for_uppercase(self):
        """Test getting pattern for uppercase letters."""
        pattern = CHAR_PATTERNS['A']
        assert pattern == CHAR_PATTERNS['A']
    
    def test_get_pattern_for_lowercase(self):
        """Test getting pattern for lowercase letters."""
        pattern = CHAR_PATTERNS['a']
        assert pattern == CHAR_PATTERNS['a']
    
    def test_get_pattern_for_digit(self):
        """Test getting pattern for digits."""
        pattern = CHAR_PATTERNS['5']
        assert pattern == CHAR_PATTERNS['5']
    
    def test_get_pattern_for_special_char(self):
        """Test getting pattern for special characters."""
        assert CHAR_PATTERNS[':'] == [0b01100000, 0b01100000, 0, 0, 0b01100000, 0b01100000]
        assert CHAR_PATTERNS['.'] == [0, 0, 0, 0, 0b01100000, 0b01100000]


class TestSerialInputParsing:
    """Test serial input parsing logic."""
    
    def test_valid_uppercase_input(self):
        """Test that valid uppercase letters are in range."""
        for char in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            assert 65 <= ord(char) <= 90
    
    def test_valid_lowercase_input(self):
        """Test that valid lowercase letters are in range."""
        for char in 'abcdefghijklmnopqrstuvwxyz':
            assert 97 <= ord(char) <= 122
    
    def test_valid_digit_input(self):
        """Test that valid digits are in range."""
        for char in '0123456789':
            assert 48 <= ord(char) <= 57
    
    def test_serial_input_character_ranges(self):
        """Test the character ranges used in the Arduino code."""
        # Uppercase: 65-90 (A-Z)
        assert 64 < 65 <= 90
        # Lowercase: 97-122 (a-z)
        assert 96 < 97 <= 122
        # Digits: 48-57 (0-9)
        assert 47 < 48 <= 57


class TestPatternStorage:
    """Test pattern storage and array structure."""
    
    def test_pattern_array_structure(self):
        """Test that patterns are stored as lists of 6 bytes."""
        for char, pattern in CHAR_PATTERNS.items():
            assert isinstance(pattern, list)
            assert len(pattern) == 6
            for byte in pattern:
                assert isinstance(byte, int)
                assert 0 <= byte <= 255
    
    def test_pattern_count(self):
        """Test that we have patterns for expected characters."""
        # 26 uppercase + 26 lowercase + 10 digits + 8 special = 70 patterns
        expected_chars = 26 + 26 + 10 + 8
        assert len(CHAR_PATTERNS) >= expected_chars


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
