"""test_example.py — Starter template for PlatformIO / embedded C tests.

C/C++ source files cannot be imported in Python. Instead:
1. Read .c/.cpp/.h files to understand the algorithms
2. Re-implement them in Python for testing
3. Compare outputs to verify correctness

Run with: pytest -v
"""

import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART


# Character patterns for 7-segment display (from the .ino file)
CHAR_PATTERNS = {
    'A': [0x70, 0x88, 0x88, 0xF8, 0x88, 0x88],
    'B': [0xF0, 0x88, 0x88, 0xF0, 0x88, 0xF8],
    'C': [0x7C, 0x80, 0x80, 0x80, 0x80, 0x7C],
    'D': [0xF0, 0x88, 0x88, 0x88, 0x88, 0xF0],
    'E': [0x7C, 0x80, 0x78, 0x80, 0x80, 0x7C],
    'F': [0x7C, 0x80, 0x78, 0x80, 0x80, 0x80],
    'G': [0x7C, 0x80, 0x98, 0x88, 0x88, 0x78],
    'H': [0x88, 0x88, 0xF8, 0x88, 0x88, 0x88],
    'I': [0xF8, 0x50, 0x50, 0x50, 0x50, 0xF8],
    'J': [0xF8, 0x10, 0x10, 0x10, 0x20, 0x70],
    'K': [0x88, 0x90, 0xA0, 0xC0, 0xA0, 0x90],
    'L': [0x80, 0x80, 0x80, 0x80, 0x80, 0x7C],
    'M': [0x82, 0xC6, 0xAA, 0x92, 0x82, 0x82],
    'N': [0x86, 0xC6, 0xA6, 0x96, 0x86, 0x86],
    'O': [0x70, 0x88, 0x88, 0x88, 0x88, 0x70],
    'P': [0x78, 0x88, 0x78, 0x80, 0x80, 0x80],
    'Q': [0x70, 0x88, 0x88, 0x88, 0x98, 0x68],
    'R': [0x78, 0x88, 0x78, 0x90, 0x80, 0x80],
    'S': [0x78, 0x80, 0x70, 0x08, 0x08, 0xF8],
    'T': [0xF8, 0x50, 0x50, 0x50, 0x50, 0x50],
    'U': [0x80, 0x80, 0x80, 0x80, 0x80, 0x7C],
    'V': [0x80, 0x80, 0x80, 0x80, 0xA0, 0x60],
    'W': [0x80, 0x80, 0x92, 0xAA, 0xC6, 0x82],
    'X': [0x42, 0x66, 0x18, 0x18, 0x66, 0x42],
    'Y': [0x78, 0x10, 0x20, 0x20, 0x20, 0x20],
    'Z': [0xF8, 0x10, 0x20, 0x40, 0x80, 0xF8],
    '0': [0x7C, 0x88, 0x88, 0x88, 0x88, 0x7C],
    '1': [0x10, 0x30, 0x50, 0x10, 0x10, 0x10],
    '2': [0x78, 0x08, 0x78, 0x80, 0x80, 0xF8],
    '3': [0x78, 0x08, 0x78, 0x08, 0x08, 0x78],
    '4': [0x08, 0x18, 0x28, 0x48, 0xF8, 0x08],
    '5': [0xF8, 0x80, 0xF8, 0x08, 0x08, 0xF8],
    '6': [0x78, 0x80, 0xF8, 0x88, 0x88, 0x78],
    '7': [0xF8, 0x10, 0x20, 0x40, 0x40, 0x40],
    '8': [0x78, 0x88, 0x88, 0x78, 0x88, 0x78],
    '9': [0x78, 0x88, 0x88, 0x78, 0x08, 0x78],
    '-': [0x00, 0x00, 0x00, 0xF0, 0x00, 0x00],
    '_': [0x00, 0x00, 0x00, 0x00, 0x00, 0xF0],
    ' ': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
    '.': [0x00, 0x00, 0x00, 0x40, 0x00, 0x00],
    '=': [0x00, 0x00, 0xF0, 0x00, 0xF0, 0x00],
}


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


def test_character_patterns():
    """Test that all character patterns are defined correctly."""
    # Test that all expected characters have patterns
    expected_chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_= .='
    for char in expected_chars:
        assert char in CHAR_PATTERNS, f"Missing pattern for character: {char}"
        pattern = CHAR_PATTERNS[char]
        # Each pattern should be 6 bytes
        assert len(pattern) == 6, f"Pattern for {char} should be 6 bytes, got {len(pattern)}"
        # Each byte should be 8 bits (0-255)
        for byte in pattern:
            assert 0 <= byte <= 255, f"Invalid byte value in pattern for {char}: {byte}"


def test_uart_mock():
    """Test the UART mock functionality."""
    uart = MockUART()
    assert uart.available() == 0
    
    uart.write(b'Hello')
    assert uart.available() == 5
    
    data = uart.read(2)
    assert data == b'He'
    assert uart.available() == 3
    
    uart.write(b'World')
    assert uart.available() == 8
    
    uart.flush()
    assert uart.available() == 0


def test_spi_simulation():
    """Test SPI communication simulation."""
    # Simulate SPI transfer
    def spi_transfer(data_byte):
        # In real hardware, this would exchange data via SPI
        # For testing, we just return a dummy response
        return data_byte ^ 0xFF  # Simple inversion for testing
    
    # Test SPI transfer with various values
    assert spi_transfer(0x00) == 0xFF
    assert spi_transfer(0xFF) == 0x00
    assert spi_transfer(0x55) == 0xAA
    assert spi_transfer(0xAA) == 0x55


def test_display_buffer_simulation():
    """Test display buffer simulation for LED matrix."""
    # Simulate the display buffer from the .ino file
    DISPLAY_WIDTH = 6
    DISPLAY_HEIGHT = 8
    
    def create_display_buffer():
        return [[0] * DISPLAY_WIDTH for _ in range(DISPLAY_HEIGHT)]
    
    def set_pixel(buffer, x, y, value):
        if 0 <= x < DISPLAY_WIDTH and 0 <= y < DISPLAY_HEIGHT:
            buffer[y][x] = value
    
    buffer = create_display_buffer()
    
    # Set some pixels
    set_pixel(buffer, 0, 0, 1)
    set_pixel(buffer, 5, 7, 1)
    
    assert buffer[0][0] == 1
    assert buffer[7][5] == 1
    assert buffer[0][1] == 0  # Should be unset
    
    # Test boundary conditions
    set_pixel(buffer, -1, 0, 1)  # Should be ignored
    set_pixel(buffer, 6, 0, 1)   # Should be ignored
    set_pixel(buffer, 0, -1, 1)  # Should be ignored
    set_pixel(buffer, 0, 8, 1)   # Should be ignored
    
    assert buffer[0][0] == 1  # Unchanged
    assert buffer[0][1] == 0  # Unchanged


# TODO: Read source files and re-implement algorithms to test here
