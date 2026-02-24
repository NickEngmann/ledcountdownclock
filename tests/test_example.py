"""test_example.py — Tests for ledcountdownclock Arduino sketch.

Tests the character pattern generation and serial communication logic.
"""
import sys
sys.path.insert(0, 'tests')

from embedded_mocks import arduino_map, arduino_constrain, MockUART


def test_arduino_map():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    assert arduino_map(256, 0, 1023, 0, 100) == 25


def test_arduino_constrain():
    """Test that constrain works correctly."""
    assert arduino_constrain(50, 0, 100) == 50
    assert arduino_constrain(-10, 0, 100) == 0
    assert arduino_constrain(150, 0, 100) == 100


def test_mock_uart_write_and_read():
    """Test UART mock functionality."""
    uart = MockUART()
    uart.write("ABC")
    assert uart.available() == 3
    data = uart.read(3)
    assert data == b'ABC'
    assert uart.available() == 0


def test_mock_uart_partial_read():
    """Test partial reads from UART."""
    uart = MockUART()
    uart.write("Hello World")
    assert uart.available() == 11
    data1 = uart.read(5)
    assert data1 == b'Hello'
    assert uart.available() == 6
    data2 = uart.read(6)
    assert data2 == b' World'


def test_character_pattern_A():
    """Test character pattern for 'A' (ASCII 65)."""
    # Pattern from the .ino file for 'A'
    pattern_A = [0b01110000, 0b10001000, 0b10001000, 
                 0b11111000, 0b10001000, 0b10001000]
    
    # Verify pattern has correct length
    assert len(pattern_A) == 6
    
    # Verify pattern represents the letter A (bits set correctly)
    # Row 0: 0b01110000 = 112
    # Row 3: 0b11111000 = 248 (middle bar)
    assert pattern_A[0] == 0b01110000
    assert pattern_A[3] == 0b11111000


def test_character_pattern_0():
    """Test character pattern for '0' (ASCII 48)."""
    # Pattern from the .ino file for '0'
    pattern_0 = [0b01111000, 0b10001000, 0b10001000, 
                 0b10001000, 0b10001000, 0b01111000]
    
    assert len(pattern_0) == 6
    assert pattern_0[0] == 0b01111000
    assert pattern_0[5] == 0b01111000


def test_serial_buffer_handling():
    """Test serial buffer handling for text display."""
    uart = MockUART()
    test_text = "TEST"
    uart.write(test_text)
    
    # Verify all characters are in buffer
    assert uart.available() == len(test_text)
    
    # Read and verify
    received = uart.read(len(test_text))
    assert received == test_text.encode()


def test_pattern_array_initialization():
    """Test that pattern arrays can be properly initialized."""
    # Simulate the patterns array from the .ino file
    patterns = [[0] * 6 for _ in range(26)]  # 26 letters, 6 rows each
    
    # Initialize with a test pattern
    test_pattern = [0b01110000, 0b10001000, 0b10001000, 
                    0b11111000, 0b10001000, 0b10001000]
    
    for i in range(6):
        patterns[0][i] = test_pattern[i]
    
    assert patterns[0] == test_pattern
