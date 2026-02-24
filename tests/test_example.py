"""test_example.py — Test suite for ledcountdownclock using re-implemented algorithms."""

import pytest
from embedded_mocks import arduino_map, arduino_constrain, MockUART


def test_arduino_map():
    """Test that value mapping works correctly."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50
    assert arduino_map(0, 0, 1023, 0, 100) == 0
    assert arduino_map(1023, 0, 1023, 0, 100) == 100


def test_arduino_constrain():
    """Test that constraint function works correctly."""
    assert arduino_constrain(5, 0, 10) == 5
    assert arduino_constrain(-1, 0, 10) == 0
    assert arduino_constrain(15, 0, 10) == 10


def test_mock_uart():
    """Test UART mock functionality."""
    uart = MockUART()
    uart.write(b"hello")
    uart.write(b"world")
    assert uart.read() == b"hello"
    assert uart.read() == b"world"
    assert uart.read() is None


def test_bcd_conversion():
    """Test BCD to decimal conversion."""
    def bcd_to_decimal(bcd):
        return (bcd >> 4) * 10 + (bcd & 0x0F)
    assert bcd_to_decimal(0x25) == 25  # 0x25 = 2*10 + 5 = 25
    assert bcd_to_decimal(0x59) == 59  # 0x59 = 5*10 + 9 = 59


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
