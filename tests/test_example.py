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


# TODO: Read source files and re-implement algorithms to test here


def test_constrain_function():
    """Test that constrain function works correctly."""
    assert arduino_constrain(50, 0, 100) == 50
    assert arduino_constrain(-10, 0, 100) == 0
    assert arduino_constrain(150, 0, 100) == 100


def test_uart_mock():
    """Test UART mock functionality."""
    uart = MockUART()
    uart.write("Hello")
    uart.write(" ")
    uart.write("World")
    assert uart.read() == "Hello World"


def test_uart_clear_buffer():
    """Test UART buffer clearing."""
    uart = MockUART()
    uart.write("Test data")
    assert uart.read() == "Test data"
    assert uart.read() == ""
    uart.write("New data")
    assert uart.read() == "New data"
