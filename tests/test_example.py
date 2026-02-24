"""test_example.py — Starter template for PlatformIO / embedded C tests.

C/C++ source files cannot be imported in Python. Instead:
1. Read .c/.cpp/.h files to understand the algorithms
2. Re-implement the core logic in Python
3. Test with pytest

See embedded_mocks.py for I2C/SPI/UART/GPIO mocks.
DO NOT modify conftest.py.
"""
import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART


def test_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_map_edge_cases():
    """Test edge cases for map function."""
    # Test minimum input maps to minimum output
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    # Test maximum input maps to maximum output
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    # Test negative ranges
    assert arduino_map(0, -100, 100, 0, 200) == 100
    # Test inverted ranges
    assert arduino_map(512, 0, 1023, 100, 0) == 50


def test_constrain_edge_cases():
    """Test edge cases for constrain function."""
    # Test value within bounds
    assert arduino_constrain(50, 0, 100) == 50
    # Test value below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    # Test value above maximum
    assert arduino_constrain(150, 0, 100) == 100
    # Test equal bounds
    assert arduino_constrain(50, 50, 50) == 50


def test_uart_initialization():
    """Test UART initialization."""
    uart = MockUART()
    assert not uart.enabled
    uart.begin(9600)
    assert uart.enabled
    assert uart.baud_rate == 9600


def test_uart_write_and_read():
    """Test UART write and read operations."""
    uart = MockUART()
    uart.begin(9600)
    uart.write(b"Hello")
    uart.write(b"World")
    assert uart.available()
    assert uart.read() == b"Hello"
    assert uart.read() == b"World"
    assert not uart.available()


def test_uart_flush():
    """Test UART flush operation."""
    uart = MockUART()
    uart.begin(9600)
    uart.write(b"Test")
    assert uart.available()
    uart.flush()
    assert not uart.available()


def test_uart_end():
    """Test UART end operation."""
    uart = MockUART()
    uart.begin(9600)
    uart.write(b"Test")
    uart.end()
    assert not uart.enabled
    uart.write(b"After end")
    assert not uart.available()


# TODO: Read source files and re-implement algorithms to test here
