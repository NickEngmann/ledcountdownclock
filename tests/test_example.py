"""test_example.py — Starter template for PlatformIO / embedded C tests.

C/C++ source files cannot be imported in Python. Instead:
1. Read .c/.cpp/.h files to understand the algorithms
2. Re-implement them in Python for testing
"""

import sys
import os
sys.path.insert(0, '')

from tests.conftest import ArduinoConstants


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, lo, hi):
    """Re-implementation of Arduino's constrain function."""
    return max(lo, min(x, hi))


def test_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


# TODO: Read source files and re-implement algorithms to test here
