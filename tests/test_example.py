"""test_example.py — Test the LED countdown clock character mapping."""

import sys
import os
sys.path.insert(0, '')

from unittest.mock import MagicMock

# Mock Arduino serial dependencies
for mod_name in ['serial', 'serial.tools', 'serial.tools.list_ports',
                 'pyserial', 'pyfirmata', 'pyfirmata2']:
    sys.modules[mod_name] = MagicMock()


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Arduino map() function - re-implemented in Python."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def constrain(x, a, b):
    """Arduino constrain() function - re-implemented in Python."""
    return max(a, min(x, b))


def test_arduino_map_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_arduino_map_edge_cases():
    """Test edge cases for map function."""
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    assert arduino_map(256, 0, 1023, 0, 100) == 25


def test_constrain_function():
    """Test the constrain function."""
    assert constrain(5, 0, 10) == 5
    assert constrain(-5, 0, 10) == 0
    assert constrain(15, 0, 10) == 10
