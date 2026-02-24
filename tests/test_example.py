"""test_example.py — Test suite for ledcountdownclock project.

Tests re-implemented algorithms from the Arduino .ino source file.
"""

import pytest
from embedded_mocks import arduino_map, arduino_constrain, ArduinoConstants


# Constants from the original code
MAX_DIGITS = 10
DISPLAY_TIME_MS = 1000


class TestValueMapping:
    """Test value mapping functions."""
    
    def test_arduino_map_mid_range(self):
        """Test that value mapping works correctly for mid-range value."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_arduino_map_min(self):
        """Test mapping minimum input to output range."""
        assert arduino_map(0, 0, 1023, 0, 100) == 0
    
    def test_arduino_map_max(self):
        """Test mapping maximum input to output range."""
        assert arduino_map(1023, 0, 1023, 0, 100) == 100
    
    def test_arduino_map_inverse(self):
        """Test inverse mapping."""
        assert arduino_map(0, 0, 100, 100, 0) == 100
        assert arduino_map(100, 0, 100, 100, 0) == 0


class TestConstrain:
    """Test constrain function."""
    
    def test_constrain_within_range(self):
        """Test that values within range are unchanged."""
        assert arduino_constrain(50, 0, 100) == 50
    
    def test_constrain_below_min(self):
        """Test that values below min are constrained to min."""
        assert arduino_constrain(-10, 0, 100) == 0
    
    def test_constrain_above_max(self):
        """Test that values above max are constrained to max."""
        assert arduino_constrain(150, 0, 100) == 100


class TestConstants:
    """Test Arduino constants."""
    
    def test_arduino_constants(self):
        """Test that Arduino constants are properly defined."""
        arduino = ArduinoConstants()
        assert arduino.HIGH == 1
        assert arduino.LOW == 0
        assert arduino.INPUT == 0
        assert arduino.OUTPUT == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
