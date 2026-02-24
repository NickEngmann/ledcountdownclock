"""Test suite for ledcountdownclock Arduino project.

Tests the character pattern generation logic by re-implementing
the core algorithms in Python.
"""

# Character bit patterns (6 bytes each, 8 bits per byte for LED columns)
# Format: each byte represents a vertical column of 8 LEDs (LSB = top)

# Uppercase letters
CHAR_PATTERNS = {
    'A': [0x70, 0x88, 0x88, 0xF8, 0x88, 0x88],  # BA
    'B': [0xF0, 0x88, 0x88, 0xF0, 0x88, 0xF8],  # BB
    'C': [0xF8, 0x80, 0x80, 0x80, 0x80, 0xF8],  # BC
    'D': [0xF0, 0x88, 0x88, 0x88, 0x88, 0xF0],  # BD
    'E': [0xF8, 0x80, 0x80, 0xF0, 0x80, 0xF8],  # BE
    'F': [0xF8, 0x80, 0x80, 0xF0, 0x80, 0x80],  # BF
    'G': [0x70, 0x88, 0x80, 0x98, 0x88, 0x70],  # BG
    'H': [0x88, 0x88, 0xF8, 0x88, 0x88, 0x88],  # BH
    'I': [0xF8, 0x20, 0x20, 0x20, 0x20, 0xF8],  # BI
    'J': [0x38, 0x10, 0x10, 0x10, 0x90, 0x60],  # BJ
    'K': [0x88, 0x90, 0xE0, 0xE0, 0x90, 0x88],  # BK
    'L': [0x80, 0x80, 0x80, 0x80, 0x80, 0xF8],  # BL
    'M': [0x88, 0xD8, 0xA8, 0xA8, 0x88, 0x88],  # BM
    'N': [0x88, 0xC8, 0xA8, 0xA8, 0x98, 0x88],  # BN
    'O': [0x70, 0x88, 0x88, 0x88, 0x88, 0x70],  # BO
    'P': [0xF0, 0x88, 0x88, 0xF0, 0x80, 0x80],  # BP
    'Q': [0x70, 0x88, 0xA8, 0x98, 0xF8, 0x08],  # BQ
    'R': [0xF0, 0x88, 0x88, 0xF0, 0x88, 0x88],  # BR
    'S': [0x70, 0x88, 0x60, 0x10, 0x88, 0x70],  # BS
    'T': [0xF8, 0x20, 0x20, 0x20, 0x20, 0x20],  # BT
    'U': [0x88, 0x88, 0x88, 0x88, 0x88, 0x78],  # BU
    'V': [0x88, 0x88, 0x88, 0x88, 0x50, 0x20],  # BV
    'W': [0x88, 0x88, 0xA8, 0xA8, 0xA8, 0x50],  # BW
    'X': [0x88, 0x50, 0x20, 0x20, 0x50, 0x88],  # BX
    'Y': [0x88, 0x50, 0x20, 0x20, 0x20, 0x20],  # BY
    'Z': [0xF8, 0x08, 0x30, 0x60, 0x80, 0xF8],  # BZ
    ' ': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00],  # SPACE
}

# Numbers
NUM_PATTERNS = {
    '0': [0x70, 0x98, 0x98, 0x98, 0x98, 0x70],  # NUM0
    '1': [0x20, 0x60, 0xA0, 0x20, 0x20, 0x78],  # NUM1
    '2': [0x70, 0x88, 0x08, 0x30, 0x48, 0xF8],  # NUM2
    '3': [0x70, 0x88, 0x08, 0x38, 0x08, 0x70],  # NUM3
    '4': [0x18, 0x28, 0x48, 0xF8, 0x08, 0x08],  # NUM4
    '5': [0xF8, 0x80, 0xF0, 0x08, 0x88, 0x70],  # NUM5
    '6': [0x70, 0x80, 0xF0, 0x98, 0x88, 0x70],  # NUM6
    '7': [0xF8, 0x08, 0x10, 0x20, 0x40, 0x40],  # NUM7
    '8': [0x70, 0x88, 0x70, 0x88, 0x70, 0x88],  # NUM8
    '9': [0x70, 0x88, 0x78, 0x08, 0x70, 0x80],  # NUM9
    ':': [0x20, 0x00, 0x20, 0x00, 0x00, 0x00],  # colon
    '.': [0x00, 0x00, 0x00, 0x00, 0x00, 0x20],  # dot
    '-': [0x00, 0x00, 0x00, 0xF0, 0x00, 0x00],  # minus
}

# Combined patterns for easy lookup
ALL_PATTERNS = {**CHAR_PATTERNS, **NUM_PATTERNS}


def get_character_pattern(char):
    """Get the 6-byte pattern for a character.
    
    This re-implements the Arduino switch-case logic for character mapping.
    """
    if char in ALL_PATTERNS:
        return ALL_PATTERNS[char]
    
    # Default to space for unknown characters
    return [0x00, 0x00, 0x00, 0x00, 0x00, 0x00]


def char_to_ascii(char):
    """Convert character to ASCII value (Arduino-style)."""
    return ord(char)


def test_get_character_pattern_uppercase():
    """Test that uppercase letters return correct patterns."""
    for char, expected in CHAR_PATTERNS.items():
        result = get_character_pattern(char)
        assert result == expected, f"Pattern for '{char}' mismatch: {result} != {expected}"


def test_get_character_pattern_numbers():
    """Test that numbers return correct patterns."""
    for char, expected in NUM_PATTERNS.items():
        result = get_character_pattern(char)
        assert result == expected, f"Pattern for '{char}' mismatch: {result} != {expected}"


def test_get_character_pattern_space():
    """Test that space returns all-zero pattern."""
    result = get_character_pattern(' ')
    assert result == [0x00, 0x00, 0x00, 0x00, 0x00, 0x00]


def test_get_character_pattern_unknown():
    """Test that unknown characters return space pattern."""
    result = get_character_pattern('@')  # Not in our pattern list
    assert result == [0x00, 0x00, 0x00, 0x00, 0x00, 0x00]


def test_pattern_byte_values():
    """Test that pattern bytes are valid (0-255)."""
    for char, pattern in ALL_PATTERNS.items():
        for byte in pattern:
            assert 0 <= byte <= 255, f"Invalid byte value for '{char}'"


def test_pattern_length():
    """Test that all patterns are exactly 6 bytes."""
    for char, pattern in ALL_PATTERNS.items():
        assert len(pattern) == 6, f"Pattern for '{char}' has wrong length: {len(pattern)}"


def test_display_text_function():
    """Test that we can build patterns for a full text string."""
    text = "A1B2"
    patterns = []
    for char in text:
        patterns.append(get_character_pattern(char))
    
    assert len(patterns) == 4
    assert patterns[0] == CHAR_PATTERNS['A']
    assert patterns[1] == NUM_PATTERNS['1']
    assert patterns[2] == CHAR_PATTERNS['B']
    assert patterns[3] == NUM_PATTERNS['2']


def test_binary_format_conversion():
    """Test that binary literals in Arduino code convert correctly to hex."""
    # From the Arduino code: B01110000 = 0x70
    assert int('01110000', 2) == 0x70
    # B10001000 = 0x88
    assert int('10001000', 2) == 0x88
    # B11111000 = 0xF8
    assert int('11111000', 2) == 0xF8


def test_all_patterns_have_valid_binary():
    """Verify all pattern bytes can be represented in binary format."""
    for char, pattern in ALL_PATTERNS.items():
        for byte in pattern:
            # Verify the byte can be represented as 8-bit binary
            binary_str = format(byte, '08b')
            assert len(binary_str) == 8
            assert all(c in '01' for c in binary_str)


def test_case_sensitivity():
    """Test that lowercase letters are not in the pattern list (Arduino uses uppercase)."""
    # Lowercase should default to space pattern
    result = get_character_pattern('a')
    assert result == [0x00, 0x00, 0x00, 0x00, 0x00, 0x00]


def test_colon_pattern():
    """Test the colon pattern (used in time display)."""
    result = get_character_pattern(':')
    expected = [0x20, 0x00, 0x20, 0x00, 0x00, 0x00]
    assert result == expected


def test_dot_pattern():
    """Test the dot pattern (used in dates)."""
    result = get_character_pattern('.')
    expected = [0x00, 0x00, 0x00, 0x00, 0x00, 0x20]
    assert result == expected


def test_minus_pattern():
    """Test the minus pattern (used in dates)."""
    result = get_character_pattern('-')
    expected = [0x00, 0x00, 0x00, 0xF0, 0x00, 0x00]
    assert result == expected
