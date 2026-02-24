"""Test suite for ledcountdownclock project."""

import sys
import os

# Add repo root to path
sys.path.insert(0, '')

from embedded_mocks import (
    arduino_map,
    arduino_constrain,
    analog_to_voltage,
    millis_to_seconds
)


def test_arduino_map_basic():
    """Test basic value mapping functionality."""
    # Test standard mapping
    assert arduino_map(512, 0, 1023, 0, 100) == 50
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    assert arduino_map(256, 0, 1023, 0, 100) == 25
    assert arduino_map(768, 0, 1023, 0, 100) == 75


def test_arduino_map_edge_cases():
    """Test edge cases for mapping function."""
    # Test with different ranges
    assert arduino_map(10, 0, 20, 0, 100) == 50
    assert arduino_map(5, 0, 10, 0, 100) == 50
    assert arduino_map(15, 10, 20, 0, 100) == 50


def test_arduino_constrain():
    """Test constrain function."""
    assert arduino_constrain(5, 0, 10) == 5
    assert arduino_constrain(-1, 0, 10) == 0
    assert arduino_constrain(11, 0, 10) == 10
    assert arduino_constrain(0, 0, 10) == 0
    assert arduino_constrain(10, 0, 10) == 10


def test_analog_to_voltage():
    """Test analog to voltage conversion."""
    # Test with 10-bit ADC and 3.3V reference
    assert analog_to_voltage(0, 10, 3.3) == 0.0
    assert analog_to_voltage(1023, 10, 3.3) == 3.3
    assert analog_to_voltage(512, 10, 3.3) == 1.65


def test_millis_to_seconds():
    """Test millis to seconds conversion."""
    assert millis_to_seconds(1000) == 1.0
    assert millis_to_seconds(500) == 0.5
    assert millis_to_seconds(2000) == 2.0
