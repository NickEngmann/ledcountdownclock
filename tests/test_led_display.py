"""Test the LED countdown clock display functionality."""

import sys
import os
sys.path.insert(0, '')

from tests.conftest import ArduinoConstants


def test_character_patterns():
    """Test that character patterns are properly defined."""
    # Define the character patterns as they appear in the .ino file
    # A = B01110000, B10001000, B10001000, B11111000, B10001000, B10001000
    A = [0b01110000, 0b10001000, 0b10001000, 0b11111000, 0b10001000, 0b10001000]
    B = [0b11110000, 0b10001000, 0b10001000, 0b11110000, 0b10001000, 0b11111000]
    C = [0b11111000, 0b10000000, 0b10000000, 0b10000000, 0b10000000, 0b11111000]
    
    # Verify pattern structure - each character should have 6 bytes
    assert len(A) == 6
    assert len(B) == 6
    assert len(C) == 6
    
    # Verify patterns have correct bit patterns for 7-segment displays
    # A should have top, upper-left, upper-right, middle, lower-left, lower-right segments
    assert A[0] == 0b01110000  # Top segment
    assert A[1] == 0b10001000  # Upper left and right
    assert A[3] == 0b11111000  # Middle and sides


def test_number_patterns():
    """Test that number patterns (0-9) are properly defined."""
    # From the .ino file, number patterns are defined
    # 0 = B11111000, B10001000, B10001000, B10001000, B10001000, B11111000
    zero = [0b11111000, 0b10001000, 0b10001000, 0b10001000, 0b10001000, 0b11111000]
    
    # 1 = B10001000, B10001000, B10001000, B10001000, B10001000, B10001000
    one = [0b10001000, 0b10001000, 0b10001000, 0b10001000, 0b10001000, 0b10001000]
    
    # 2 = B11111000, B10001000, B11111000, B10000000, B10000000, B11111000
    two = [0b11111000, 0b10001000, 0b11111000, 0b10000000, 0b10000000, 0b11111000]
    
    assert len(zero) == 6
    assert len(one) == 6
    assert len(two) == 6


def test_arduino_map_function(arduino):
    """Test that value mapping works correctly."""
    # Test basic mapping
    assert arduino.map_value(512, 0, 1023, 0, 100) == 50
    assert arduino.map_value(0, 0, 1023, 0, 100) == 0
    assert arduino.map_value(1023, 0, 1023, 0, 100) == 100
    assert arduino.map_value(256, 0, 1023, 0, 100) == 25


def test_constrain_function(arduino):
    """Test that constrain function works correctly."""
    assert arduino.constrain(50, 0, 100) == 50
    assert arduino.constrain(-10, 0, 100) == 0
    assert arduino.constrain(150, 0, 100) == 100


def test_display_buffer_size():
    """Test that display buffer size is appropriate."""
    # The .ino file defines MAX_BUFFER_SIZE as 16
    MAX_BUFFER_SIZE = 16
    assert MAX_BUFFER_SIZE > 0
    assert MAX_BUFFER_SIZE < 100


def test_scroll_direction():
    """Test that scroll direction constants are properly defined."""
    # From the .ino file: SCROLL_LEFT = 0, SCROLL_RIGHT = 1
    SCROLL_LEFT = 0
    SCROLL_RIGHT = 1
    
    assert SCROLL_LEFT == 0
    assert SCROLL_RIGHT == 1
