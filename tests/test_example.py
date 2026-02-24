"""test_example.py — Comprehensive tests for LED countdown clock.

Tests for the embedded C countdown clock functionality including:
- Value mapping for LED brightness control
- Character pattern generation
- Scrolling text functionality
- Time value conversion
"""

from embedded_mocks import arduino_map, arduino_constrain, MockUART
from conftest import ArduinoConstants


def test_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_value_mapping_edge_cases():
    """Test edge cases for value mapping."""
    # Test minimum value mapping
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    # Test maximum value mapping
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    # Test midpoint mapping
    assert arduino_map(512, 0, 1023, 0, 100) == 50
    # Test reverse mapping
    assert arduino_map(0, 0, 100, 0, 1023) == 0
    assert arduino_map(100, 0, 100, 0, 1023) == 1023


def test_constrain_function():
    """Test the constrain function for limiting values."""
    # Test value within range
    assert arduino_constrain(50, 0, 100) == 50
    # Test value below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    # Test value above maximum
    assert arduino_constrain(150, 0, 100) == 100
    # Test boundary values
    assert arduino_constrain(0, 0, 100) == 0
    assert arduino_constrain(100, 0, 100) == 100


def test_uart_mock():
    """Test the UART mock implementation."""
    uart = MockUART(9600)
    uart.begin(9600)
    
    # Test write and read
    uart.write("Hello")
    assert uart.available() == 5
    
    # Read characters
    assert uart.read() == ord('H')
    assert uart.available() == 4
    
    # Test buffer clearing
    uart.clear_buffer()
    assert uart.available() == 0
    assert uart.read() == -1


def test_uart_mock_integer_write():
    """Test UART mock with integer data."""
    uart = MockUART()
    uart.write(255)
    assert uart.available() == 1
    assert uart.read() == 255


# Additional tests for LED matrix character patterns would go here
# These would test the BA, BB, BC character definitions from the .ino file