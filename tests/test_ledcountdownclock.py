"""Test suite for ledcountdownclock Arduino project.

Tests the character-to-pattern mapping logic re-implemented in Python.
"""

import pytest

# Character patterns as defined in the Arduino sketch
# Each pattern is a list of 6 bytes representing the LED pattern for a character

# Uppercase letters A-Z (indices 0-25)
CHAR_PATTERNS = {
    'A': [0o70, 0o110, 0o110, 0o170, 0o110, 0o110],
    'B': [0o170, 0o104, 0o104, 0o170, 0o104, 0o177],
    'C': [0o177, 0o040, 0o040, 0o040, 0o040, 0o177],
    'D': [0o170, 0o104, 0o104, 0o104, 0o104, 0o170],
    'E': [0o177, 0o040, 0o040, 0o170, 0o040, 0o177],
    'F': [0o177, 0o040, 0o040, 0o170, 0o040, 0o040],
    'G': [0o070, 0o104, 0o040, 0o114, 0o104, 0o070],
    'H': [0o104, 0o104, 0o177, 0o104, 0o104, 0o104],
    'I': [0o177, 0o020, 0o020, 0o020, 0o020, 0o177],
    'J': [0o070, 0o010, 0o010, 0o010, 0o110, 0o060],
    'K': [0o104, 0o110, 0o170, 0o170, 0o110, 0o104],
    'L': [0o040, 0o040, 0o040, 0o040, 0o040, 0o177],
    'M': [0o104, 0o164, 0o154, 0o154, 0o104, 0o104],
    'N': [0o104, 0o164, 0o144, 0o144, 0o124, 0o104],
    'O': [0o070, 0o104, 0o104, 0o104, 0o104, 0o070],
    'P': [0o170, 0o104, 0o104, 0o170, 0o040, 0o040],
    'Q': [0o070, 0o104, 0o144, 0o124, 0o174, 0o010],
    'R': [0o170, 0o104, 0o104, 0o170, 0o104, 0o104],
    'S': [0o070, 0o104, 0o060, 0o010, 0o104, 0o070],
    'T': [0o177, 0o020, 0o020, 0o020, 0o020, 0o020],
    'U': [0o104, 0o104, 0o104, 0o104, 0o104, 0o077],
    'V': [0o104, 0o104, 0o104, 0o104, 0o050, 0o020],
    'W': [0o104, 0o104, 0o154, 0o154, 0o154, 0o050],
    'X': [0o104, 0o050, 0o020, 0o020, 0o050, 0o104],
    'Y': [0o104, 0o050, 0o020, 0o020, 0o020, 0o020],
    'Z': [0o177, 0o010, 0o030, 0o060, 0o100, 0o177],
    ' ': [0o000, 0o000, 0o000, 0o000, 0o000, 0o000],
}

# Numbers 0-9
NUMBER_PATTERNS = {
    '0': [0o070, 0o114, 0o124, 0o124, 0o144, 0o070],
    '1': [0o020, 0o060, 0o120, 0o020, 0o020, 0o077],
    '2': [0o070, 0o104, 0o004, 0o070, 0o100, 0o177],
    '3': [0o170, 0o004, 0o004, 0o070, 0o004, 0o170],
    '4': [0o104, 0o104, 0o104, 0o177, 0o004, 0o004],
    '5': [0o177, 0o040, 0o170, 0o004, 0o104, 0o070],
    '6': [0o177, 0o040, 0o177, 0o104, 0o104, 0o177],
    '7': [0o177, 0o004, 0o004, 0o070, 0o004, 0o004],
    '8': [0o177, 0o104, 0o177, 0o104, 0o104, 0o177],
    '9': [0o177, 0o104, 0o177, 0o004, 0o004, 0o177],
}

# Symbols
SYMBOL_PATTERNS = {
    ':': [0o060, 0o060, 0o000, 0o000, 0o060, 0o060],
    '.': [0o000, 0o000, 0o000, 0o000, 0o060, 0o060],
    ',': [0o000, 0o000, 0o000, 0o030, 0o030, 0o060],
    '-': [0o000, 0o000, 0o177, 0o177, 0o000, 0o000],
    '/': [0o010, 0o020, 0o040, 0o040, 0o100, 0o200],
    '?': [0o070, 0o104, 0o010, 0o020, 0o000, 0o020],
    '!': [0o020, 0o077, 0o077, 0o020, 0o000, 0o020],
}


def get_character_pattern(char):
    """Get the LED pattern for a character, mimicking the Arduino logic."""
    if 'A' <= char <= 'Z':
        return CHAR_PATTERNS[char]
    elif 'a' <= char <= 'z':
        return CHAR_PATTERNS[char.upper()]
    elif '0' <= char <= '9':
        return NUMBER_PATTERNS[char]
    else:
        if char == ' ':
            return CHAR_PATTERNS[' ']
        elif char == ':':
            return SYMBOL_PATTERNS[':']
        elif char == '.':
            return SYMBOL_PATTERNS['.']
        elif char == ',':
            return SYMBOL_PATTERNS[',']
        elif char == '-':
            return SYMBOL_PATTERNS['-']
        elif char == '/':
            return SYMBOL_PATTERNS['/']
        elif char == '?':
            return SYMBOL_PATTERNS['?']
        elif char == '!':
            return SYMBOL_PATTERNS['!']
        else:
            return CHAR_PATTERNS[' ']


class TestCharacterPatterns:
    """Test character pattern definitions."""
    
    def test_uppercase_a_pattern(self):
        pattern = get_character_pattern('A')
        expected = [0o70, 0o110, 0o110, 0o170, 0o110, 0o110]
        assert pattern == expected
    
    def test_uppercase_z_pattern(self):
        pattern = get_character_pattern('Z')
        expected = [0o177, 0o010, 0o030, 0o060, 0o100, 0o177]
        assert pattern == expected
    
    def test_lowercase_conversion(self):
        assert get_character_pattern('a') == get_character_pattern('A')
        assert get_character_pattern('z') == get_character_pattern('Z')
    
    def test_number_zero_pattern(self):
        pattern = get_character_pattern('0')
        expected = [0o070, 0o114, 0o124, 0o124, 0o144, 0o070]
        assert pattern == expected
    
    def test_number_nine_pattern(self):
        pattern = get_character_pattern('9')
        expected = [0o177, 0o104, 0o177, 0o004, 0o004, 0o177]
        assert pattern == expected
    
    def test_space_pattern(self):
        pattern = get_character_pattern(' ')
        expected = [0o000, 0o000, 0o000, 0o000, 0o000, 0o000]
        assert pattern == expected
    
    def test_colon_pattern(self):
        pattern = get_character_pattern(':')
        expected = [0o060, 0o060, 0o000, 0o000, 0o060, 0o060]
        assert pattern == expected
    
    def test_dot_pattern(self):
        pattern = get_character_pattern('.')
        expected = [0o000, 0o000, 0o000, 0o000, 0o060, 0o060]
        assert pattern == expected
    
    def test_comma_pattern(self):
        pattern = get_character_pattern(',')
        expected = [0o000, 0o000, 0o000, 0o030, 0o030, 0o060]
        assert pattern == expected
    
    def test_hyphen_pattern(self):
        pattern = get_character_pattern('-')
        expected = [0o000, 0o000, 0o177, 0o177, 0o000, 0o000]
        assert pattern == expected
    
    def test_slash_pattern(self):
        pattern = get_character_pattern('/')
        expected = [0o010, 0o020, 0o040, 0o040, 0o100, 0o200]
        assert pattern == expected
    
    def test_question_mark_pattern(self):
        pattern = get_character_pattern('?')
        expected = [0o070, 0o104, 0o010, 0o020, 0o000, 0o020]
        assert pattern == expected
    
    def test_exclamation_mark_pattern(self):
        pattern = get_character_pattern('!')
        expected = [0o020, 0o077, 0o077, 0o020, 0o000, 0o020]
        assert pattern == expected


class TestStringConversion:
    """Test conversion of strings to patterns."""
    
    def test_convert_hello(self):
        text = "HELLO"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 5
        assert patterns[0] == get_character_pattern('H')
        assert patterns[1] == get_character_pattern('E')
        assert patterns[2] == get_character_pattern('L')
        assert patterns[3] == get_character_pattern('L')
        assert patterns[4] == get_character_pattern('O')
    
    def test_convert_world(self):
        text = "WORLD"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 5
        assert patterns[0] == get_character_pattern('W')
        assert patterns[1] == get_character_pattern('O')
        assert patterns[2] == get_character_pattern('R')
        assert patterns[3] == get_character_pattern('L')
        assert patterns[4] == get_character_pattern('D')
    
    def test_convert_mixed_case(self):
        text = "Hello"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 5
        assert patterns[0] == get_character_pattern('H')
        assert patterns[1] == get_character_pattern('e')
    
    def test_convert_numbers(self):
        text = "2024"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 4
        assert patterns[0] == get_character_pattern('2')
        assert patterns[1] == get_character_pattern('0')
        assert patterns[2] == get_character_pattern('2')
        assert patterns[3] == get_character_pattern('4')
    
    def test_convert_with_symbols(self):
        text = "Merry Christmas!"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 16
        assert patterns[5] == get_character_pattern(' ')  # space
        assert patterns[15] == get_character_pattern('!')  # exclamation
    
    def test_convert_time_format(self):
        text = "12:30"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 5
        assert patterns[2] == get_character_pattern(':')  # colon
    
    def test_convert_date_format(self):
        text = "12/25"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 5
        assert patterns[2] == get_character_pattern('/')  # slash
    
    def test_convert_with_comma(self):
        text = "Hello, World!"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 13
        assert patterns[5] == get_character_pattern(',')  # comma
    
    def test_convert_with_hyphen(self):
        text = "Merry-Chrismas"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 14
        assert patterns[5] == get_character_pattern('-')  # hyphen
    
    def test_convert_with_dot(self):
        text = "12.25"
        patterns = [get_character_pattern(c) for c in text]
        assert len(patterns) == 5
        assert patterns[2] == get_character_pattern('.')  # dot


class TestEdgeCases:
    """Test edge cases and unknown characters."""
    
    def test_unknown_character_defaults_to_space(self):
        """Unknown characters should default to space pattern."""
        pattern = get_character_pattern('@')
        expected = [0o000, 0o000, 0o000, 0o000, 0o000, 0o000]
        assert pattern == expected
    
    def test_empty_string(self):
        """Empty string should produce empty list."""
        patterns = [get_character_pattern(c) for c in ""]
        assert len(patterns) == 0
    
    def test_all_special_characters(self):
        """Test all supported special characters."""
        special_chars = [' ', ':', '.', ',', '-', '/', '?', '!']
        for char in special_chars:
            pattern = get_character_pattern(char)
            assert len(pattern) == 6
            assert all(isinstance(b, int) for b in pattern)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
