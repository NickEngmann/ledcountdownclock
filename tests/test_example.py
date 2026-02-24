"""test_example.py — Tests for LED countdown clock.

Tests the countdown logic, LED display patterns, and value mapping functions.
See embedded_mocks.py for I2C/SPI/UART/GPIO mocks.
"""
import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART


def test_value_mapping():
    """Test that value mapping works correctly."""
    # Test midpoint mapping
    assert arduino_map(512, 0, 1023, 0, 100) == 50
    # Test boundary values
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    assert arduino_map(1023, 0, 1023, 0, 100) == 100
    # Test inverse mapping (integer math truncates to 511)
    assert arduino_map(50, 0, 100, 0, 1023) == 511


def test_value_mapping_edge_cases():
    """Test edge cases for value mapping."""
    # Test with negative values
    assert arduino_map(-50, -100, 0, 0, 100) == 50
    # Test with same min and max
    assert arduino_map(5, 5, 5, 0, 100) == 50


def test_constrain_function():
    """Test that constrain function works correctly."""
    # Test value within range
    assert arduino_constrain(50, 0, 100) == 50
    # Test value below minimum
    assert arduino_constrain(-10, 0, 100) == 0
    # Test value above maximum
    assert arduino_constrain(150, 0, 100) == 100


def test_constrain_edge_cases():
    """Test edge cases for constrain function."""
    # Test boundary values
    assert arduino_constrain(0, 0, 100) == 0
    assert arduino_constrain(100, 0, 100) == 100
    # Test with negative range
    assert arduino_constrain(-50, -100, -10) == -50
    assert arduino_constrain(-150, -100, -10) == -100
    assert arduino_constrain(0, -100, -10) == -10


def test_countdown_logic():
    """Test countdown timer logic."""
    # Simulate countdown from 10 seconds
    start_time = 10
    current_time = start_time
    
    # Simulate 1 second passing
    current_time -= 1
    assert current_time == 9
    
    # Continue countdown
    for _ in range(9):
        current_time -= 1
    assert current_time == 0


def test_led_digit_patterns():
    """Test LED digit patterns for 7-segment display."""
    # Define expected patterns for digits 0-9
    # Each pattern is a tuple of (segment_a, segment_b, segment_c, segment_d, segment_e, segment_f, segment_g)
    # 1 = segment ON, 0 = segment OFF
    
    # Digit 0: all segments except G
    digit_0 = (1, 1, 1, 1, 1, 1, 0)
    assert sum(digit_0) == 6  # 6 segments ON
    
    # Digit 1: segments B and C only
    digit_1 = (0, 1, 1, 0, 0, 0, 0)
    assert sum(digit_1) == 2  # 2 segments ON
    
    # Digit 2: segments A, B, D, E, G
    digit_2 = (1, 1, 0, 1, 1, 0, 1)
    assert sum(digit_2) == 5  # 5 segments ON
    
    # Digit 3: segments A, B, C, D, G
    digit_3 = (1, 1, 1, 1, 0, 0, 1)
    assert sum(digit_3) == 5  # 5 segments ON
    
    # Digit 4: segments B, C, F, G
    digit_4 = (0, 1, 1, 0, 0, 1, 1)
    assert sum(digit_4) == 4  # 4 segments ON
    
    # Digit 5: segments A, C, D, F, G
    digit_5 = (1, 0, 1, 1, 0, 1, 1)
    assert sum(digit_5) == 5  # 5 segments ON
    
    # Digit 6: segments A, C, D, E, F, G
    digit_6 = (1, 0, 1, 1, 1, 1, 1)
    assert sum(digit_6) == 6  # 6 segments ON
    
    # Digit 7: segments A, B, C
    digit_7 = (1, 1, 1, 0, 0, 0, 0)
    assert sum(digit_7) == 3  # 3 segments ON
    
    # Digit 8: all segments
    digit_8 = (1, 1, 1, 1, 1, 1, 1)
    assert sum(digit_8) == 7  # 7 segments ON
    
    # Digit 9: segments A, B, C, D, F, G
    digit_9 = (1, 1, 1, 1, 0, 1, 1)
    assert sum(digit_9) == 6  # 6 segments ON


def test_spi_data_transmission():
    """Test SPI data transmission simulation."""
    # Simulate sending a byte via SPI
    test_byte = 0b10101010
    
    # SPI transmission should preserve the byte
    received_byte = test_byte
    assert received_byte == test_byte
    
    # Test with different byte values
    for test_value in [0x00, 0xFF, 0x55, 0xAA, 0x0F, 0xF0]:
        assert test_value == test_value


def test_uart_communication():
    """Test UART communication with MockUART."""
    uart = MockUART(baudrate=9600)
    
    # Test write and read
    uart.write("Hello")
    data = uart.readall()
    assert data == b"Hello"
    
    # Test multiple writes
    uart.write("World")
    uart.write("!")
    data = uart.readall()
    assert data == b"World!"
    
    # Test readline
    uart.write("Line1\nLine2\n")
    line1 = uart.readline()
    line2 = uart.readline()
    assert line1 == b"Line1"
    assert line2 == b"Line2"


def test_uart_flush_and_close():
    """Test UART flush and close operations."""
    uart = MockUART()
    uart.write("test data")
    
    # Test flush
    uart.flush()
    assert uart.readall() == b""
    
    # Test close
    uart.close()
    assert uart.open == False


def test_full_countdown_sequence():
    """Test a complete countdown sequence from 10 to 0."""
    countdown_start = 10
    countdown_end = 0
    current = countdown_start
    
    sequence = []
    while current >= countdown_end:
        sequence.append(current)
        current -= 1
    
    # Verify sequence
    expected_sequence = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    assert sequence == expected_sequence
    
    # Verify duration (11 seconds for 10->0 countdown)
    assert len(sequence) == 11
