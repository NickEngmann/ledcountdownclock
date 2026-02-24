"""test_example.py — Tests for LED countdown clock embedded C code.

Tests re-implemented Python versions of core Arduino algorithms:
- make_word(): converts position and turn to byte values
- Character pattern lookups for A-Z, 0-9, and symbols
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Arduino map() function - remaps a number from one range to another."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def arduino_constrain(x, a, b):
    """Arduino constrain() function - constrains a value to a specified range."""
    return max(a, min(x, b))


def make_word_reimplemented(scrolling_word_turn, position, turn=0):
    """Reimplementation of make_word() from ledcountdownclock.ino.
    
    This function creates a byte by checking if a specific bit position
    is set in the scrolling_word array and setting the corresponding bit
    in the result byte.
    
    Original C++ code:
    byte make_word (long posistion,byte turn){
      byte dummy_word = 0;
      for(int q=0;q<8;q++){
        if(scrolling_word[turn] & (posistion<<q))
          dummy_word |= 0x01<<q;
      }
      return dummy_word;
    }
    """
    dummy_word = 0
    for q in range(8):
        # Check if (scrolling_word[turn] & (position << q)) is non-zero
        if scrolling_word_turn & (position << q):
            dummy_word |= 0x01 << q
    return dummy_word


# Character patterns from dummy_array in ledcountdownclock.ino
# Each character is represented by 6 bytes (5 columns + 1 padding)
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
    'SPACE': [0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b00000000],
    '.': [0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b01100000, 0b01100000],
    ':': [0b01100000, 0b01100000, 0b00000000, 0b00000000, 0b01100000, 0b01100000],
    '-': [0b00000000, 0b00000000, 0b11111000, 0b11111000, 0b00000000, 0b00000000],
    ',': [0b00000000, 0b00000000, 0b00000000, 0b00110000, 0b00110000, 0b01100000],
    '/': [0b00001000, 0b00010000, 0b00100000, 0b00100000, 0b01000000, 0b10000000],
    '?': [0b01110000, 0b10001000, 0b00010000, 0b00100000, 0b00000000, 0b00100000],
    '!': [0b00100000, 0b01110000, 0b01110000, 0b00100000, 0b00000000, 0b00100000],
}


def test_arduino_map_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_arduino_map_edge_cases():
    """Test edge cases for map function."""
    # Minimum value
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    # Maximum value
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    # Midpoint
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_arduino_constrain():
    """Test constrain function."""
    # Value within range
    assert arduino_constrain(50, 0, 100) == 50
    # Value below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    # Value above maximum
    assert arduino_constrain(150, 0, 100) == 100


def test_make_word_basic():
    """Test basic make_word functionality.
    
    The make_word function checks if bits in scrolling_word match position<<q patterns.
    For each q from 0-7, if (scrolling_word & (position << q)) is non-zero,
    then bit q is set in the result byte.
    """
    # Test with all zeros - should return 0
    scrolling_word = [0x00000000] * 6
    result = make_word_reimplemented(scrolling_word[0], 0x01000000, 0)
    assert result == 0x00
    
    # When scrolling_word has bit 24 set (0x01000000) and position is 0x01000000:
    # For q=0: (0x01000000 << 0) = 0x01000000, and (0x01000000 & 0x01000000) != 0, so bit 0 is set
    scrolling_word[0] = 0x01000000
    result = make_word_reimplemented(scrolling_word[0], 0x01000000, 0)
    assert result == 0x01


def test_make_word_multiple_bits():
    """Test make_word with multiple bits set."""
    scrolling_word = [0x00000000] * 6
    
    # When scrolling_word has bits 24 and 25 set (0x03000000) and position is 0x01000000:
    # For q=0: (0x01000000 << 0) = 0x01000000, and (0x03000000 & 0x01000000) != 0, so bit 0 is set
    # For q=1: (0x01000000 << 1) = 0x02000000, and (0x03000000 & 0x02000000) != 0, so bit 1 is set
    scrolling_word[0] = 0x03000000
    result = make_word_reimplemented(scrolling_word[0], 0x01000000, 0)
    assert result == 0x03


def test_make_word_position_mapping():
    """Test that position mapping works correctly for different positions."""
    scrolling_word = [0x00000000] * 6
    
    # Test position 0x01000000 (bit 24)
    # When scrolling_word has bit 24 set
    scrolling_word[0] = 0x01000000
    result = make_word_reimplemented(scrolling_word[0], 0x01000000, 0)
    assert result == 0x01
    
    # Test position 0x00010000 (bit 16)
    # When scrolling_word has bit 16 set
    scrolling_word[0] = 0x00010000
    result = make_word_reimplemented(scrolling_word[0], 0x00010000, 0)
    assert result == 0x01
    
    # Test position 0x00000100 (bit 8)
    # When scrolling_word has bit 8 set
    scrolling_word[0] = 0x00000100
    result = make_word_reimplemented(scrolling_word[0], 0x00000100, 0)
    assert result == 0x01


def test_character_pattern_a():
    """Test character pattern for 'A'."""
    pattern = CHAR_PATTERNS['A']
    assert len(pattern) == 6
    assert pattern[0] == 0b01110000
    assert pattern[1] == 0b10001000
    assert pattern[2] == 0b10001000
    assert pattern[3] == 0b11111000
    assert pattern[4] == 0b10001000
    assert pattern[5] == 0b10001000


def test_character_pattern_zero():
    """Test character pattern for '0'."""
    pattern = CHAR_PATTERNS['0']
    assert len(pattern) == 6
    assert pattern[0] == 0b01110000
    assert pattern[1] == 0b10011000
    assert pattern[2] == 0b10101000
    assert pattern[3] == 0b10101000
    assert pattern[4] == 0b11001000
    assert pattern[5] == 0b01110000


def test_character_pattern_space():
    """Test character pattern for space."""
    pattern = CHAR_PATTERNS['SPACE']
    assert len(pattern) == 6
    assert pattern == [0] * 6


def test_character_pattern_dot():
    """Test character pattern for dot."""
    pattern = CHAR_PATTERNS['.']
    assert len(pattern) == 6
    assert pattern[4] == 0b01100000
    assert pattern[5] == 0b01100000


def test_all_patterns_have_six_bytes():
    """Verify all character patterns have exactly 6 bytes."""
    for char, pattern in CHAR_PATTERNS.items():
        assert len(pattern) == 6, f"Pattern for '{char}' has {len(pattern)} bytes, expected 6"


def test_all_patterns_are_valid_bytes():
    """Verify all pattern values are valid bytes (0-255)."""
    for char, pattern in CHAR_PATTERNS.items():
        for byte_val in pattern:
            assert 0 <= byte_val <= 255, f"Pattern for '{char}' contains invalid byte: {byte_val}"
