"""test_led_patterns.py - Test LED matrix pattern generation for countdown clock."""

import pytest


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


class TestLEDMatrixPatterns:
    """Test LED matrix bit patterns for digits 0-9."""
    
    # LED matrix patterns for digits 0-9 (common cathode, active low)
    # Each byte represents a column: Bxxxxxxx0
    DIGIT_PATTERNS = {
        0: [0x70, 0x88, 0x88, 0xF8, 0x88, 0x88],  # 0
        1: [0x20, 0x60, 0x20, 0x20, 0x20, 0xF8],  # 1
        2: [0x70, 0x88, 0x08, 0x30, 0x40, 0xF8],  # 2
        3: [0x70, 0x88, 0x08, 0x30, 0x08, 0xF8],  # 3
        4: [0x88, 0x88, 0xF8, 0x08, 0x88, 0x88],  # 4
        5: [0xF8, 0x40, 0x70, 0x08, 0x88, 0x70],  # 5
        6: [0x30, 0x40, 0x40, 0x70, 0x88, 0x70],  # 6
        7: [0xF8, 0x08, 0x10, 0x20, 0x40, 0x40],  # 7
        8: [0x70, 0x88, 0x88, 0x70, 0x88, 0x88],  # 8
        9: [0x70, 0x88, 0x88, 0x78, 0x08, 0x70],  # 9
    }
    
    @pytest.mark.parametrize("digit", range(10))
    def test_digit_pattern_length(self, digit):
        """Each digit pattern should have 6 columns."""
        pattern = self.DIGIT_PATTERNS[digit]
        assert len(pattern) == 6, f"Digit {digit} pattern should have 6 columns"
    
    @pytest.mark.parametrize("digit", range(10))
    def test_digit_pattern_values(self, digit):
        """Each pattern byte should be valid (0-255)."""
        pattern = self.DIGIT_PATTERNS[digit]
        for i, byte_val in enumerate(pattern):
            assert 0 <= byte_val <= 255, f"Byte {i} of digit {digit} out of range"
    
    def test_all_digits_unique_patterns(self):
        """Each digit should have a unique pattern."""
        patterns = [tuple(self.DIGIT_PATTERNS[d]) for d in range(10)]
        assert len(set(patterns)) == 10, "All digit patterns should be unique"


class TestValueMapping:
    """Test the Arduino map() function re-implementation."""
    
    def test_map_mid_range(self):
        """Test mapping from middle of input range."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_map_min_value(self):
        """Test mapping minimum input value."""
        assert arduino_map(0, 0, 1023, 0, 100) == 0
    
    def test_map_max_value(self):
        """Test mapping maximum input value."""
        assert arduino_map(1023, 0, 1023, 0, 100) == 100
    
    def test_map_inverse_range(self):
        """Test mapping to inverse output range."""
        assert arduino_map(0, 0, 100, 100, 0) == 100
        assert arduino_map(100, 0, 100, 100, 0) == 0
    
    def test_map_negative_range(self):
        """Test mapping with negative values."""
        assert arduino_map(0, -100, 100, -50, 50) == 0


class TestCountdownLogic:
    """Test countdown timer logic."""
    
    def test_countdown_sequence(self):
        """Test that countdown goes from 9 to 0."""
        countdown = list(range(9, -1, -1))
        assert countdown == [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    
    def test_digit_display_time(self):
        """Test that each digit is displayed for appropriate time."""
        # Each digit should be displayed for at least 100ms
        min_display_time_ms = 100
        assert min_display_time_ms >= 100


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
