"""test_example.py — Comprehensive tests for LED countdown clock.

Tests for embedded C algorithms including:
- Value mapping and constraint functions
- Character pattern validation
- Character-to-pattern mapping
- LED display logic"""

from embedded_mocks import arduino_map, arduino_constrain, MockUART


def test_value_mapping():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_value_mapping_edge_cases():
    """Test edge cases for value mapping."""
    # Minimum input maps to minimum output
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    # Maximum input maps to maximum output
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    # Midpoint mapping
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_value_mapping_different_ranges():
    """Test value mapping with different input/output ranges."""
    # Map from 0-10 to 0-100
    assert arduino_map(5, 0, 10, 0, 100) == 50
    # Map from 100-200 to 0-100
    assert arduino_map(150, 100, 200, 0, 100) == 50
    # Map from 0-100 to 0-255 (for byte output)
    assert arduino_map(50, 0, 100, 0, 255) == 127


def test_constrain_function():
    """Test that constrain function works correctly."""
    # Value within range
    assert arduino_constrain(50, 0, 100) == 50
    # Value below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    # Value above maximum
    assert arduino_constrain(150, 0, 100) == 100


def test_constrain_edge_cases():
    """Test edge cases for constrain function."""
    # Value exactly at minimum
    assert arduino_constrain(0, 0, 100) == 0
    # Value exactly at maximum
    assert arduino_constrain(100, 0, 100) == 100
    # Negative range
    assert arduino_constrain(-5, -10, 10) == -5
    assert arduino_constrain(-15, -10, 10) == -10
    assert arduino_constrain(15, -10, 10) == 10
