"""Test suite for ledcountdownclock embedded C algorithms."""

import pytest


# Character patterns as defined in the Arduino sketch
# Each character is a 6-byte pattern representing the LED matrix
# Note: Arduino uses octal (0o prefix), converted to decimal for Python

# Uppercase letters A-Z (octal values converted to decimal)
CHAR_PATTERNS = {
    'A': [48, 72, 72, 120, 72, 72],
    'B': [120, 72, 72, 120, 72, 124],
    'C': [124, 64, 64, 64, 64, 124],
    'D': [120, 68, 68, 68, 68, 120],
    'E': [124, 64, 64, 120, 64, 124],
    'F': [124, 64, 64, 120, 64, 64],
    'G': [48, 72, 64, 78, 72, 48],
    'H': [72, 72, 124, 72, 72, 72],
    'I': [124, 16, 16, 16, 16, 124],
    'J': [60, 32, 32, 32, 72, 48],
    'K': [72, 72, 120, 120, 72, 72],
    'L': [64, 64, 64, 64, 64, 124],
    'M': [72, 100, 90, 90, 72, 72],
    'N': [72, 100, 90, 90, 84, 72],
    'O': [48, 72, 72, 72, 72, 48],
    'P': [120, 72, 72, 120, 64, 64],
    'Q': [48, 72, 90, 84, 124, 4],
    'R': [120, 72, 72, 120, 72, 72],
    'S': [48, 72, 48, 24, 72, 48],
    'T': [124, 16, 16, 16, 16, 16],
    'U': [72, 72, 72, 72, 72, 60],
    'V': [72, 72, 72, 72, 42, 16],
    'W': [72, 72, 90, 90, 90, 40],
    'X': [72, 42, 16, 16, 42, 72],
    'Y': [72, 42, 16, 16, 16, 16],
    'Z': [124, 8, 28, 52, 64, 124],
}

# Numbers 0-9 (octal values converted to decimal)
NUMBERS = {
    '0': [60, 76, 84, 84, 100, 60],
    '1': [16, 48, 96, 16, 16, 60],
    '2': [60, 72, 4, 56, 64, 124],
    '3': [120, 4, 4, 124, 4, 120],
    '4': [72, 72, 72, 124, 4, 4],
    '5': [124, 64, 120, 4, 72, 60],
    '6': [124, 64, 124, 72, 72, 124],
    '7': [124, 4, 4, 124, 4, 4],
    '8': [124, 72, 124, 72, 72, 124],
    '9': [124, 72, 124, 4, 4, 124],
}

# Special characters (octal values converted to decimal)
SPECIAL = {
    'colon': [48, 48, 0, 0, 48, 48],
    'dot': [0, 0, 0, 0, 48, 48],
    'comma': [0, 0, 0, 48, 48, 96],
    'divide': [8, 16, 32, 32, 64, 128],
    'line': [0, 0, 124, 124, 0, 0],
    'question': [56, 72, 8, 16, 0, 16],
    'mark': [16, 60, 60, 16, 0, 16],
    'space': [0, 0, 0, 0, 0, 0],
}


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain function."""
    return max(a, min(x, b))


def char_to_pattern(char):
    """Convert a character to its LED matrix pattern."""
    char = char.upper()
    if 'A' <= char <= 'Z':
        return CHAR_PATTERNS[char]
    elif '0' <= char <= '9':
        return NUMBERS[char]
    elif char == ':':
        return SPECIAL['colon']
    elif char == '.':
        return SPECIAL['dot']
    elif char == ',':
        return SPECIAL['comma']
    elif char == '/':
        return SPECIAL['divide']
    elif char == '-':
        return SPECIAL['line']
    elif char == '?':
        return SPECIAL['question']
    elif char == '!':
        return SPECIAL['mark']
    elif char == ' ':
        return SPECIAL['space']
    else:
        return SPECIAL['space']


def make_word(position, turn, scrolling_word):
    """Re-implementation of the make_word function.
    
    Converts a position and turn into a byte pattern.
    """
    dummy_word = 0
    for q in range(8):
        if scrolling_word[turn] & (position << q):
            dummy_word |= 0x01 << q
    return dummy_word


class TestArduinoMap:
    """Tests for the arduino_map function."""
    
    def test_map_mid_range(self):
        """Test mapping from middle of input range to output range."""
        result = arduino_map(512, 0, 1023, 0, 100)
        assert result == 50
    
    def test_map_min_value(self):
        """Test mapping minimum input value."""
        result = arduino_map(0, 0, 1023, 0, 100)
        assert result == 0
    
    def test_map_max_value(self):
        """Test mapping maximum input value."""
        result = arduino_map(1023, 0, 1023, 0, 100)
        assert result == 100
    
    def test_map_custom_range(self):
        """Test mapping with custom ranges."""
        result = arduino_map(50, 0, 100, 0, 255)
        assert result == 127
    
    def test_map_negative_range(self):
        """Test mapping with negative values."""
        result = arduino_map(0, -100, 100, 0, 200)
        assert result == 100


class TestArduinoConstrain:
    """Tests for the arduino_constrain function."""
    
    def test_constrain_within_range(self):
        """Test constraining a value within the range."""
        result = arduino_constrain(50, 0, 100)
        assert result == 50
    
    def test_constrain_below_min(self):
        """Test constraining a value below minimum."""
        result = arduino_constrain(-10, 0, 100)
        assert result == 0
    
    def test_constrain_above_max(self):
        """Test constraining a value above maximum."""
        result = arduino_constrain(150, 0, 100)
        assert result == 100


class TestCharacterPatterns:
    """Tests for character pattern definitions."""
    
    def test_letter_a(self):
        """Test pattern for letter A."""
        pattern = char_to_pattern('A')
        assert len(pattern) == 6
        assert pattern == CHAR_PATTERNS['A']
    
    def test_letter_z(self):
        """Test pattern for letter Z."""
        pattern = char_to_pattern('Z')
        assert len(pattern) == 6
        assert pattern == CHAR_PATTERNS['Z']
    
    def test_number_0(self):
        """Test pattern for number 0."""
        pattern = char_to_pattern('0')
        assert len(pattern) == 6
        assert pattern == NUMBERS['0']
    
    def test_number_9(self):
        """Test pattern for number 9."""
        pattern = char_to_pattern('9')
        assert len(pattern) == 6
        assert pattern == NUMBERS['9']
    
    def test_colon(self):
        """Test pattern for colon."""
        pattern = char_to_pattern(':')
        assert len(pattern) == 6
        assert pattern == SPECIAL['colon']
    
    def test_space(self):
        """Test pattern for space."""
        pattern = char_to_pattern(' ')
        assert len(pattern) == 6
        assert pattern == SPECIAL['space']
    
    def test_unknown_char(self):
        """Test pattern for unknown character (should return space)."""
        pattern = char_to_pattern('@')
        assert len(pattern) == 6
        assert pattern == SPECIAL['space']
    
    def test_case_insensitive(self):
        """Test that lowercase letters map to uppercase patterns."""
        lower_pattern = char_to_pattern('a')
        upper_pattern = char_to_pattern('A')
        assert lower_pattern == upper_pattern


class TestMakeWord:
    """Tests for the make_word function."""
    
    def test_make_word_basic(self):
        """Test basic make_word functionality."""
        scrolling_word = [0x00000000, 0x00000000, 0x00000000]
        result = make_word(0x01000000, 0, scrolling_word)
        assert result == 0
    
    def test_make_word_with_data(self):
        """Test make_word with actual data in scrolling_word."""
        scrolling_word = [0x01000000, 0x00000000, 0x00000000]
        result = make_word(0x01000000, 0, scrolling_word)
        assert result == 1
    
    def test_make_word_multiple_bits(self):
        """Test make_word with multiple bits set."""
        scrolling_word = [0x03000000, 0x00000000, 0x00000000]
        result = make_word(0x01000000, 0, scrolling_word)
        assert result == 3


class TestFullWordDisplay:
    """Tests for full word display functionality."""
    
    def test_word_to_patterns(self):
        """Test converting a word to patterns."""
        word = "ABC"
        patterns = [char_to_pattern(c) for c in word]
        assert len(patterns) == 3
        assert patterns[0] == CHAR_PATTERNS['A']
        assert patterns[1] == CHAR_PATTERNS['B']
        assert patterns[2] == CHAR_PATTERNS['C']
    
    def test_time_display(self):
        """Test converting a time format to patterns."""
        time_str = "12:34"
        patterns = [char_to_pattern(c) for c in time_str]
        assert len(patterns) == 5
        assert patterns[0] == NUMBERS['1']
        assert patterns[1] == NUMBERS['2']
        assert patterns[2] == SPECIAL['colon']
        assert patterns[3] == NUMBERS['3']
        assert patterns[4] == NUMBERS['4']


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
