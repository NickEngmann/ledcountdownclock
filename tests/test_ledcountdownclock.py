"""Test suite for ledcountdownclock Arduino project.

Tests the core algorithms re-implemented in Python since Arduino .ino files
cannot be imported directly in Python.
"""

import pytest

# Character pattern definitions from the Arduino sketch
# These are the 6-byte patterns for each character
CHAR_PATTERNS = {
    # Uppercase letters (A-Z) - indices 0-25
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
    # Numbers (0-9) - indices 27-36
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
    # Special characters
    ' ': [0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b00000000],
    ':': [0b01100000, 0b01100000, 0b00000000, 0b00000000, 0b01100000, 0b01100000],
    '.': [0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b01100000, 0b01100000],
    ',': [0b00000000, 0b00000000, 0b00000000, 0b00110000, 0b00110000, 0b01100000],
    '-': [0b00000000, 0b00000000, 0b11111000, 0b11111000, 0b00000000, 0b00000000],
    '/': [0b00001000, 0b00010000, 0b00100000, 0b00100000, 0b01000000, 0b10000000],
    '?': [0b01110000, 0b10001000, 0b00010000, 0b00100000, 0b00000000, 0b00100000],
    '!': [0b00100000, 0b01110000, 0b01110000, 0b00100000, 0b00000000, 0b00100000],
}


def get_character_pattern(char):
    """Get the 6-byte pattern for a character."""
    if char in CHAR_PATTERNS:
        return CHAR_PATTERNS[char]
    return CHAR_PATTERNS[' ']


def char_to_pattern_index(char):
    """Calculate the pattern index for a character based on Arduino logic."""
    if 'A' <= char <= 'Z':
        return ord(char) - 65
    elif 'a' <= char <= 'z':
        return ord(char) - 53
    elif char == ' ':
        return 26
    elif char == ':':
        return 38
    elif char == '.':
        return 39
    elif char == ',':
        return 40
    elif char == '-':
        return 41
    elif char == '/':
        return 37
    elif char == '?':
        return 42
    elif char == '!':
        return 43
    elif '0' <= char <= '9':
        return ord(char) - 48 + 27
    return 26


def make_word_test(scrolling_word, position, turn):
    """Re-implementation of Arduino make_word function."""
    dummy_word = 0
    for q in range(8):
        shifted = position << q
        if scrolling_word[turn] & shifted:
            dummy_word |= (1 << q)
    return dummy_word


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino constrain() function."""
    return max(a, min(x, b))


class TestCharacterPatterns:
    """Tests for character pattern definitions and lookups."""
    
    def test_uppercase_letter_a(self):
        """Test pattern for uppercase A."""
        pattern = get_character_pattern('A')
        assert len(pattern) == 6
        assert pattern[0] == 0b01110000
        assert pattern[1] == 0b10001000
        assert pattern[4] == 0b10001000
        assert pattern[5] == 0b10001000
    
    def test_uppercase_letter_z(self):
        """Test pattern for uppercase Z."""
        pattern = get_character_pattern('Z')
        assert len(pattern) == 6
        assert pattern[0] == 0b11111000
        assert pattern[5] == 0b11111000
    
    def test_number_zero(self):
        """Test pattern for number 0."""
        pattern = get_character_pattern('0')
        assert len(pattern) == 6
        assert pattern[0] == 0b01110000
        assert pattern[5] == 0b01110000
    
    def test_number_nine(self):
        """Test pattern for number 9."""
        pattern = get_character_pattern('9')
        assert len(pattern) == 6
        assert pattern[0] == 0b11111000
        assert pattern[5] == 0b11111000
    
    def test_space_character(self):
        """Test pattern for space character."""
        pattern = get_character_pattern(' ')
        assert pattern == [0] * 6
    
    def test_colon_character(self):
        """Test pattern for colon."""
        pattern = get_character_pattern(':')
        assert len(pattern) == 6
        assert pattern[0] == 0b01100000
        assert pattern[1] == 0b01100000
    
    def test_dot_character(self):
        """Test pattern for dot."""
        pattern = get_character_pattern('.')
        assert len(pattern) == 6
        assert pattern[4] == 0b01100000
        assert pattern[5] == 0b01100000
    
    def test_unknown_character_defaults_to_space(self):
        """Test that unknown characters default to space pattern."""
        pattern = get_character_pattern('@')
        assert pattern == [0] * 6


class TestCharacterToIndexMapping:
    """Tests for character to pattern index mapping."""
    
    def test_uppercase_a_index(self):
        """Test that 'A' maps to index 0."""
        assert char_to_pattern_index('A') == 0
    
    def test_uppercase_z_index(self):
        """Test that 'Z' maps to index 25."""
        assert char_to_pattern_index('Z') == 25
    
    def test_lowercase_a_index(self):
        """Test that 'a' maps to index 27."""
        assert char_to_pattern_index('a') == 27
    
    def test_lowercase_z_index(self):
        """Test that 'z' maps to index 52."""
        assert char_to_pattern_index('z') == 52
    
    def test_space_index(self):
        """Test that space maps to index 26."""
        assert char_to_pattern_index(' ') == 26
    
    def test_number_zero_index(self):
        """Test that '0' maps to index 27."""
        assert char_to_pattern_index('0') == 27
    
    def test_number_nine_index(self):
        """Test that '9' maps to index 36."""
        assert char_to_pattern_index('9') == 36
    
    def test_colon_index(self):
        """Test that ':' maps to index 38."""
        assert char_to_pattern_index(':') == 38
    
    def test_slash_index(self):
        """Test that '/' maps to index 37."""
        assert char_to_pattern_index('/') == 37
    
    def test_question_mark_index(self):
        """Test that '?' maps to index 42."""
        assert char_to_pattern_index('?') == 42
    
    def test_exclamation_mark_index(self):
        """Test that '!' maps to index 43."""
        assert char_to_pattern_index('!') == 43
    
    def test_unknown_character_defaults_to_space_index(self):
        """Test that unknown characters default to space index."""
        assert char_to_pattern_index('@') == 26


class TestMakeWordFunction:
    """Tests for the make_word function logic."""
    
    def test_make_word_basic(self):
        """Test basic make_word functionality."""
        scrolling_word = [0x01000000, 0, 0, 0, 0, 0]
        result = make_word_test(scrolling_word, 0x01000000, 0)
        assert result == 0b00000001
    
    def test_make_word_shifted_bits(self):
        """Test make_word with shifted bits."""
        scrolling_word = [0x02000000, 0, 0, 0, 0, 0]
        result = make_word_test(scrolling_word, 0x01000000, 0)
        assert result == 0b00000010
    
    def test_make_word_multiple_bits(self):
        """Test make_word with multiple bits set."""
        scrolling_word = [0x03000000, 0, 0, 0, 0, 0]
        result = make_word_test(scrolling_word, 0x01000000, 0)
        assert result == 0b00000011
    
    def test_make_word_different_turn(self):
        """Test make_word with different turn values."""
        scrolling_word = [0, 0x01000000, 0, 0, 0, 0]
        result = make_word_test(scrolling_word, 0x01000000, 1)
        assert result == 0b00000001
    
    def test_make_word_no_matching_bits(self):
        """Test make_word when no bits match."""
        scrolling_word = [0x00000001, 0, 0, 0, 0, 0]
        result = make_word_test(scrolling_word, 0x01000000, 0)
        assert result == 0b00000000


class TestArduinoMapFunction:
    """Tests for the Arduino map() function re-implementation."""
    
    def test_map_halfway(self):
        """Test mapping halfway through range."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_map_min_value(self):
        """Test mapping minimum value."""
        assert arduino_map(0, 0, 1023, 0, 100) == 0
    
    def test_map_max_value(self):
        """Test mapping maximum value."""
        assert arduino_map(1023, 0, 1023, 0, 100) == 100
    
    def test_map_reversed_range(self):
        """Test mapping with reversed output range."""
        assert arduino_map(0, 0, 1023, 100, 0) == 100
        assert arduino_map(1023, 0, 1023, 100, 0) == 0
    
    def test_map_custom_range(self):
        """Test mapping with custom ranges."""
        assert arduino_map(5, 0, 10, 0, 100) == 50
