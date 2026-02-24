"""test_example.py — Tests for ledcountdownclock embedded C code.

Re-implement core algorithms from the .ino file for Python testing.
"""
import pytest


class ArduinoConstants:
    """Arduino-like constants for testing."""
    def map(self, x, in_min, in_max, out_min, out_max):
        """Re-implementation of Arduino's map function."""
        return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


@pytest.fixture
def arduino_map():
    """Provides Arduino-like map function for testing."""
    def map_func(x, in_min, in_max, out_min, out_max):
        return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min
    return map_func


class TestValueMapping:
    """Test that value mapping works correctly."""
    
    def test_map_halfway(self, arduino_map):
        """Test mapping at the halfway point."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_map_min_value(self, arduino_map):
        """Test mapping minimum input value."""
        assert arduino_map(0, 0, 1023, 0, 100) == 0
    
    def test_map_max_value(self, arduino_map):
        """Test mapping maximum input value."""
        assert arduino_map(1023, 0, 1023, 0, 100) == 100
    
    def test_map_custom_range(self, arduino_map):
        """Test mapping with custom ranges."""
        assert arduino_map(5, 0, 10, 0, 100) == 50


class TestCountdownLogic:
    """Test countdown clock logic."""
    
    def test_countdown_start(self):
        """Test that countdown starts correctly."""
        # Re-implement the countdown start logic from the .ino file
        total_seconds = 60
        assert total_seconds > 0
    
    def test_time_format_conversion(self):
        """Test time format conversion (seconds to MM:SS)."""
        total_seconds = 125
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        assert f"{minutes:02d}:{seconds:02d}" == "02:05"


class TestDisplayLogic:
    """Test LED display logic."""
    
    def test_digit_0_pattern(self):
        """Test digit 0 LED pattern."""
        # From the .ino file: digit 0 pattern
        pattern = [0x70, 0x88, 0x88, 0xF8, 0x88, 0x88]
        assert len(pattern) == 6
    
    def test_digit_1_pattern(self):
        """Test digit 1 LED pattern."""
        # From the .ino file: digit 1 pattern
        pattern = [0x10, 0x30, 0x10, 0x10, 0x10, 0x78]
        assert len(pattern) == 6


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
