"""test_example.py — Tests for ledcountdownclock project.

This module tests the re-implemented algorithms from the embedded C code.
"""

import sys
sys.path.insert(0, 'tests')

from embedded_mocks import (
    arduino_map,
    arduino_constrain,
    get_uart,
    get_arduino_consts,
    ArduinoConstants
)


def test_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    assert arduino_map(256, 0, 1023, 0, 100) == 25
    assert arduino_map(768, 0, 1023, 0, 100) == 75


def test_constrain():
    """Test that constrain function works correctly."""
    assert arduino_constrain(50, 0, 100) == 50
    assert arduino_constrain(-10, 0, 100) == 0
    assert arduino_constrain(150, 0, 100) == 100
    assert arduino_constrain(0, 0, 100) == 0
    assert arduino_constrain(100, 0, 100) == 100


def test_uart_write_read():
    """Test UART mock write and read operations."""
    uart = get_uart()
    uart.reset()
    
    # Test writing and reading a string
    uart.write("Hello")
    assert uart.available() == 5
    
    # Read all characters
    assert uart.read() == ord('H')
    assert uart.available() == 4
    assert uart.read() == ord('e')
    assert uart.available() == 3
    assert uart.read() == ord('l')
    assert uart.available() == 2
    assert uart.read() == ord('l')
    assert uart.available() == 1
    assert uart.read() == ord('o')
    assert uart.available() == 0
    
    # Now write a byte value
    uart.write(255)
    assert uart.available() == 1
    assert uart.read() == 255
    assert uart.available() == 0


def test_uart_empty_read():
    """Test UART read when buffer is empty."""
    uart = get_uart()
    uart.reset()
    
    # Read from empty buffer should return -1
    assert uart.read() == -1
    assert uart.available() == 0


def test_arduino_constants():
    """Test Arduino constants."""
    consts = get_arduino_consts()
    assert consts.HIGH == 1
    assert consts.LOW == 0
    assert consts.INPUT == 0
    assert consts.OUTPUT == 1
    assert consts.LED_BUILTIN == 13
