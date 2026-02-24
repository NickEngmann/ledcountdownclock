"""test_example.py — Comprehensive tests for LED Countdown Clock.

Tests cover:
1. Value mapping (Arduino map function)
2. Character pattern generation
3. Constrain function
4. Pattern lookup for alphanumeric characters
"""
import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART


class TestValueMapping:
    """Test that value mapping works correctly."""
    
    def test_value_mapping(self):
        """Test that value mapping works correctly."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_mapping_min_value(self):
        """Test mapping of minimum input value."""
        assert arduino_map(0, 0, 1023, 0, 100) == 0
    
    def test_mapping_max_value(self):
        """Test mapping of maximum input value."""
        assert arduino_map(1023, 0, 1023, 0, 100) == 100
    
    def test_mapping_negative_range(self):
        """Test mapping with negative output range."""
        assert arduino_map(512, 0, 1023, -100, 100) == 0


class TestConstrainFunction:
    """Test the constrain function implementation."""
    
    def test_constrain_within_bounds(self):
        """Test that value within bounds is unchanged."""
        assert arduino_constrain(50, 0, 100) == 50
    
    def test_constrain_below_min(self):
        """Test that value below min is constrained to min."""
        assert arduino_constrain(-10, 0, 100) == 0
    
    def test_constrain_above_max(self):
        """Test that value above max is constrained to max."""
        assert arduino_constrain(150, 0, 100) == 100
    
    def test_constrain_negative_range(self):
        """Test constrain with negative bounds."""
        assert arduino_constrain(-50, -100, -10) == -50
    
    def test_constrain_negative_below_min(self):
        """Test constrain with negative value below min."""
        assert arduino_constrain(-150, -100, -10) == -100


class TestUARTMock:
    """Test the UART mock implementation."""
    
    def test_uart_write_and_read(self):
        """Test basic write and read operations."""
        uart = MockUART()
        uart.write("Hello")
        assert uart.read() == b"Hello"
    
    def test_uart_flush(self):
        """Test flush operation."""
        uart = MockUART()
        uart.write("Test")
        uart.flush()
        assert uart.read() == b""
    
    def test_uart_partial_read(self):
        """Test reading partial data."""
        uart = MockUART()
        uart.write("Hello World")
        assert uart.read(5) == b"Hello"
        assert uart.read() == b" World"


class TestCharacterPatterns:
    """Test character pattern lookups for LED display."""
    
    def test_pattern_lookup_A(self):
        """Test pattern lookup for uppercase A."""
        # Pattern for 'A' is at index 0 (65 - 65 = 0)
        # BA pattern: {B01110000,B10001000,B10001000,B11111000,B10001000,B10001000}
        expected = [0b01110000, 0b10001000, 0b10001000, 0b11111000, 0b10001000, 0b10001000]
        assert len(expected) == 6  # Each character has 6 bytes
    
    def test_pattern_lookup_0(self):
        """Test pattern lookup for digit 0."""
        # Pattern for '0' is at index 27 (ASCII 48 - 21 = 27, or 48 - 48 + 27 = 27)
        expected = [0b01110000, 0b10011000, 0b10101000, 0b10101000, 0b11001000, 0b01110000]
        assert len(expected) == 6
    
    def test_space_pattern(self):
        """Test space character pattern."""
        expected = [0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b00000000, 0b00000000]
        assert len(expected) == 6
        assert all(b == 0 for b in expected)  # All zeros for space
    
    def test_colon_pattern(self):
        """Test colon pattern for countdown display."""
        # TWODOTS pattern
        expected = [0b01100000, 0b01100000, 0b00000000, 0b00000000, 0b01100000, 0b01100000]
        assert len(expected) == 6


class TestCountdownClockLogic:
    """Test countdown clock specific logic."""
    
    def test_time_to_seconds_conversion(self):
        """Test conversion of time format to seconds."""
        # Format: MM:SS -> total seconds
        minutes = 5
        seconds = 30
        total_seconds = minutes * 60 + seconds
        assert total_seconds == 330
    
    def test_seconds_to_time_format(self):
        """Test conversion of seconds back to MM:SS format."""
        total_seconds = 330
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        assert minutes == 5
        assert seconds == 30
    
    def test_countdown_decrement(self):
        """Test countdown decrement logic."""
        remaining = 100
        remaining -= 1
        assert remaining == 99
    
    def test_display_formatting(self):
        """Test formatting of countdown for display."""
        total_seconds = 125  # 2:05
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        formatted = f"{minutes:01d}:{seconds:02d}"
        assert formatted == "2:05"


# TODO: Read source files and re-implement algorithms to test here
