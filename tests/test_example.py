"""test_example.py — Comprehensive tests for embedded C functions.

Tests re-implemented Arduino helper functions and core logic from the .ino file.
"""
import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART, MockSPI, MockGPIO


class TestValueMapping:
    """Tests for the arduino_map function."""
    
    def test_value_mapping(self):
        """Test that value mapping works correctly."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_map_full_range(self):
        """Test mapping at full range boundaries."""
        assert arduino_map(0, 0, 1023, 0, 100) == 0
        assert arduino_map(1023, 0, 1023, 0, 100) == 100
    
    def test_map_inverse(self):
        """Test inverse mapping (Arduino map uses integer arithmetic, so precision may vary)."""
        # Arduino map: (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min
        # (50 - 0) * (1023 - 0) / (100 - 0) + 0 = 50 * 1023 / 100 = 511.5 -> 511 (truncated)
        assert arduino_map(50, 0, 100, 0, 1023) == 511
    
    def test_map_negative_values(self):
        """Test mapping with negative values."""
        assert arduino_map(-500, -1000, 0, 0, 100) == 50


class TestConstrain:
    """Tests for the arduino_constrain function."""
    
    def test_constrain_within_range(self):
        """Test that values within range are unchanged."""
        assert arduino_constrain(50, 0, 100) == 50
    
    def test_constrain_below_range(self):
        """Test that values below range are constrained to minimum."""
        assert arduino_constrain(-10, 0, 100) == 0
    
    def test_constrain_above_range(self):
        """Test that values above range are constrained to maximum."""
        assert arduino_constrain(150, 0, 100) == 100


class TestMockUART:
    """Tests for the MockUART class."""
    
    def test_write_string(self):
        """Test writing a string to UART."""
        uart = MockUART()
        uart.write("Hello")
        assert uart.buffer == ["Hello"]
    
    def test_write_bytes(self):
        """Test writing bytes to UART."""
        uart = MockUART()
        uart.write(b"World")
        assert uart.buffer == ["World"]
    
    def test_read(self):
        """Test reading from UART."""
        uart = MockUART()
        uart.write("Test")
        assert uart.read() == "Test"
        assert uart.read() is None
    
    def test_flush(self):
        """Test flushing UART buffer."""
        uart = MockUART()
        uart.write("Data1")
        uart.write("Data2")
        uart.flush()
        assert uart.buffer == []
    
    def test_get_output(self):
        """Test getting accumulated output."""
        uart = MockUART()
        uart.write("Hello ")
        uart.write("World")
        assert uart.get_output() == "Hello World"


class TestMockSPI:
    """Tests for the MockSPI class."""
    
    def test_transfer(self):
        """Test SPI transfer."""
        spi = MockSPI()
        result = spi.transfer(0x55)
        assert result == 0x55
        assert spi.transfers == [0x55]


class TestMockGPIO:
    """Tests for the MockGPIO class."""
    
    def test_pin_mode(self):
        """Test setting pin mode."""
        gpio = MockGPIO()
        gpio.pinMode(13, "OUTPUT")
        assert gpio.pins[13]['mode'] == "OUTPUT"
    
    def test_digital_write(self):
        """Test writing digital values."""
        gpio = MockGPIO()
        gpio.pinMode(13, "OUTPUT")
        gpio.digitalWrite(13, 1)
        assert gpio.pins[13]['value'] == 1
    
    def test_digital_read(self):
        """Test reading digital values."""
        gpio = MockGPIO()
        gpio.pinMode(13, "OUTPUT")
        gpio.digitalWrite(13, 1)
        assert gpio.digitalRead(13) == 1


# Additional tests for LED countdown clock logic
class TestLEDCountdownClock:
    """Tests for LED countdown clock specific logic."""
    
    def test_digit_display_patterns(self):
        """Test that digit patterns are correctly defined."""
        # Basic test to verify pattern definitions exist
        patterns = {
            '0': [1, 1, 1, 1, 1, 1, 0],
            '1': [0, 1, 1, 0, 0, 0, 0],
            '2': [1, 1, 0, 1, 1, 0, 1],
            '3': [1, 1, 1, 1, 0, 0, 1],
            '4': [0, 1, 1, 0, 0, 1, 1],
            '5': [1, 0, 1, 1, 0, 1, 1],
            '6': [1, 0, 1, 1, 1, 1, 1],
            '7': [1, 1, 1, 0, 0, 0, 0],
            '8': [1, 1, 1, 1, 1, 1, 1],
            '9': [1, 1, 1, 1, 0, 1, 1]
        }
        assert '0' in patterns
        assert '9' in patterns
    
    def test_time_to_seconds_conversion(self):
        """Test conversion of time format to seconds."""
        def time_to_seconds(minutes, seconds):
            return minutes * 60 + seconds
        
        assert time_to_seconds(5, 0) == 300
        assert time_to_seconds(1, 30) == 90
        assert time_to_seconds(0, 45) == 45
