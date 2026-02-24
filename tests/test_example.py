"""test_example.py — Starter template for PlatformIO / embedded C tests.

C/C++ source files cannot be imported in Python. Instead:
1. Read .c/.cpp/.h files to understand the algorithms
2. Re-implement the core logic in Python
3. Test with pytest

See embedded_mocks.py for I2C/SPI/UART/GPIO mocks.
DO NOT modify conftest.py.
"""
import pytest


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Arduino map() function re-implementation."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Arduino constrain() function re-implementation."""
    return max(a, min(x, b))


def test_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_value_mapping_edge_cases():
    """Test edge cases for value mapping."""
    # Test minimum input maps to minimum output
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    # Test maximum input maps to maximum output
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    # Test midpoint input maps to midpoint output
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_constrain_function():
    """Test constrain function works correctly."""
    # Value within range
    assert arduino_constrain(50, 0, 100) == 50
    # Value below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    # Value above maximum
    assert arduino_constrain(150, 0, 100) == 100


# TODO: Read source files and re-implement algorithms to test here
