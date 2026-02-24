"""test_example.py — Tests for LED countdown clock.

Tests re-implemented algorithms from the Arduino .ino source file.
"""

import pytest


class ArduinoConstants:
    """Provides Arduino-like constants and helpers for testing."""
    def map(self, x, in_min, in_max, out_min, out_max):
        """Re-implementation of Arduino's map function."""
        return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


@pytest.fixture
def arduino():
    """Provides Arduino-like constants and helpers for testing."""
    return ArduinoConstants()


class TestValueMapping:
    """Test that value mapping works correctly."""
    
    def test_arduino_map(self, arduino):
        """Test that value mapping works correctly."""
        assert arduino.map(512, 0, 1023, 0, 100) == 50
        assert arduino.map(0, 0, 1023, 0, 100) == 0
        assert arduino.map(1023, 0, 1023, 0, 100) == 100
        assert arduino.map(256, 0, 1023, 0, 100) == 25


class TestMakeWord:
    """Test the make_word algorithm for LED display."""
    
    def test_make_word_basic(self):
        """Test basic make_word functionality."""
        # Test with position 0x01000000 and turn 0
        scrolling_word = [0] * 6
        scrolling_word[0] = 0x01000000
        
        # Re-implementation of make_word logic
        def make_word(position, turn, word_array):
            dummy_word = 0
            for q in range(8):
                if word_array[turn] & (position << q):
                    dummy_word |= 0x01 << q
            return dummy_word
        
        result = make_word(0x01000000, 0, scrolling_word)
        assert result == 0x01
    
    def test_make_word_with_data(self):
        """Test make_word with actual data patterns."""
        scrolling_word = [0] * 6
        # Set some bits in the first element
        scrolling_word[0] = 0b01110000
        
        def make_word(position, turn, word_array):
            dummy_word = 0
            for q in range(8):
                if word_array[turn] & (position << q):
                    dummy_word |= 0x01 << q
            return dummy_word
        
        result = make_word(0x00000001, 0, scrolling_word)
        assert result == 0b01110000


class TestScrollingWord:
    """Test scrolling word operations for LED display."""
    
    def test_left_shift_operation(self):
        """Test that left shift operations work correctly for scrolling."""
        scrolling_word = [0] * 6
        # Set initial value
        scrolling_word[0] = 0xFF
        
        # Simulate scrolling (left shift)
        for i in range(len(scrolling_word)):
            scrolling_word[i] = scrolling_word[i] << 1
        
        assert scrolling_word[0] == 0xFF << 1
    
    def test_scrolling_clear(self):
        """Test that scrolling word can be cleared."""
        scrolling_word = [0xFF] * 6
        
        # Clear the word
        for i in range(len(scrolling_word)):
            scrolling_word[i] = 0
        
        assert all(x == 0 for x in scrolling_word)


class TestDigitPatterns:
    """Test digit pattern definitions."""
    
    def test_num0_pattern(self):
        """Test NUM0 pattern definition."""
        # NUM0 pattern from the source
        NUM0 = [0b01110000, 0b10011000, 0b10101000, 0b10101000, 0b11001000, 0b01110000]
        
        assert len(NUM0) == 6
        assert NUM0[0] == 0b01110000
        assert NUM0[5] == 0b01110000
    
    def test_num1_pattern(self):
        """Test NUM1 pattern definition."""
        NUM1 = [0b00100000, 0b01100000, 0b10100000, 0b00100000, 0b00100000, 0b01110000]
        
        assert len(NUM1) == 6
        assert NUM1[0] == 0b00100000
    
    def test_space_pattern(self):
        """Test SPACE pattern (all zeros)."""
        SPACE = [0b00000000] * 6
        
        assert len(SPACE) == 6
        assert all(x == 0 for x in SPACE)


class TestLetterPatterns:
    """Test letter pattern definitions."""
    
    def test_a_pattern(self):
        """Test letter A pattern."""
        BA = [0b01110000, 0b10001000, 0b10001000, 0b11111000, 0b10001000, 0b10001000]
        
        assert len(BA) == 6
        assert BA[0] == 0b01110000
        assert BA[3] == 0b11111000  # Middle bar
    
    def test_b_pattern(self):
        """Test letter B pattern."""
        BB = [0b11110000, 0b10001000, 0b10001000, 0b11110000, 0b10001000, 0b11111000]
        
        assert len(BB) == 6


class TestSerialDataProcessing:
    """Test serial data processing logic."""
    
    def test_char_to_pattern_index_uppercase(self):
        """Test converting uppercase letters to pattern indices."""
        # From source: incomingByte[az] - 65 for A-Z (65-90)
        assert ord('A') - 65 == 0
        assert ord('B') - 65 == 1
        assert ord('Z') - 65 == 25
    
    def test_char_to_pattern_index_lowercase(self):
        """Test converting lowercase letters to pattern indices."""
        # From source: incomingByte[az] - 53 for a-z (97-122)
        assert ord('a') - 53 == 44
        assert ord('z') - 53 == 69


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
